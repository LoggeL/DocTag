"""LLM-based document tagging service."""

import json
from typing import Optional
from dataclasses import dataclass

from app.core.config import get_settings


@dataclass
class DocumentTags:
    """Container for LLM-extracted document metadata."""
    title: str
    category: str
    tags: list[str]
    summary: str
    language: str
    document_type: str
    key_topics: list[str]
    extracted_entities: dict


TAGGING_PROMPT = """Analyze the following document content and extract structured metadata.

Document Content:
---
{content}
---

Provide your analysis as a JSON object with the following fields:
- title: A concise, descriptive title for the document (max 100 chars)
- category: The main category (e.g., "Business", "Legal", "Technical", "Academic", "Financial", "Medical", "Personal", "Government", "Marketing", "Other")
- tags: A list of 3-7 relevant tags/keywords
- summary: A brief 2-3 sentence summary of the document's main content
- language: The primary language of the document (e.g., "English", "Spanish", "French")
- document_type: The type of document (e.g., "Invoice", "Contract", "Report", "Letter", "Manual", "Article", "Form", "Resume", "Presentation", "Other")
- key_topics: A list of 2-5 main topics covered
- extracted_entities: An object containing:
  - people: List of person names mentioned
  - organizations: List of organization/company names
  - dates: List of important dates mentioned
  - locations: List of locations/addresses mentioned
  - amounts: List of monetary amounts or quantities mentioned

Respond ONLY with valid JSON, no additional text."""


class LLMTagger:
    """Service for tagging documents using LLM."""
    
    def __init__(self):
        """Initialize the LLM tagger."""
        self.settings = get_settings()
        self.provider = self.settings.llm_provider.lower()
        
    def _get_openai_client(self):
        """Get OpenAI client."""
        from openai import OpenAI
        return OpenAI(api_key=self.settings.openai_api_key)
    
    def _get_anthropic_client(self):
        """Get Anthropic client."""
        from anthropic import Anthropic
        return Anthropic(api_key=self.settings.anthropic_api_key)
    
    def tag_document(self, markdown_content: str) -> DocumentTags:
        """Tag a document using the configured LLM.
        
        Args:
            markdown_content: Extracted markdown content from the document
            
        Returns:
            DocumentTags with extracted metadata
        """
        # Truncate content if too long (keep first ~8000 chars for context window)
        max_content_length = 8000
        if len(markdown_content) > max_content_length:
            truncated_content = markdown_content[:max_content_length] + "\n\n[Content truncated...]"
        else:
            truncated_content = markdown_content
        
        prompt = TAGGING_PROMPT.format(content=truncated_content)
        
        if self.provider == "openai":
            return self._tag_with_openai(prompt)
        elif self.provider == "anthropic":
            return self._tag_with_anthropic(prompt)
        else:
            raise ValueError(f"Unknown LLM provider: {self.provider}")
    
    def _tag_with_openai(self, prompt: str) -> DocumentTags:
        """Tag document using OpenAI."""
        client = self._get_openai_client()
        
        response = client.chat.completions.create(
            model=self.settings.llm_model,
            messages=[
                {
                    "role": "system",
                    "content": "You are a document analysis expert. Extract structured metadata from documents."
                },
                {"role": "user", "content": prompt}
            ],
            response_format={"type": "json_object"},
            temperature=0.1,
        )
        
        result = json.loads(response.choices[0].message.content)
        return self._parse_result(result)
    
    def _tag_with_anthropic(self, prompt: str) -> DocumentTags:
        """Tag document using Anthropic."""
        client = self._get_anthropic_client()
        
        response = client.messages.create(
            model=self.settings.llm_model,
            max_tokens=2000,
            messages=[
                {"role": "user", "content": prompt}
            ],
        )
        
        # Extract JSON from response
        content = response.content[0].text
        # Try to find JSON in the response
        try:
            result = json.loads(content)
        except json.JSONDecodeError:
            # Try to extract JSON from markdown code block
            import re
            json_match = re.search(r'```(?:json)?\s*([\s\S]*?)\s*```', content)
            if json_match:
                result = json.loads(json_match.group(1))
            else:
                raise ValueError("Could not parse LLM response as JSON")
        
        return self._parse_result(result)
    
    def _parse_result(self, result: dict) -> DocumentTags:
        """Parse LLM result into DocumentTags."""
        return DocumentTags(
            title=result.get("title", "Untitled Document"),
            category=result.get("category", "Other"),
            tags=result.get("tags", []),
            summary=result.get("summary", ""),
            language=result.get("language", "Unknown"),
            document_type=result.get("document_type", "Other"),
            key_topics=result.get("key_topics", []),
            extracted_entities=result.get("extracted_entities", {}),
        )


def get_llm_tagger() -> LLMTagger:
    """Get LLM tagger instance."""
    return LLMTagger()
