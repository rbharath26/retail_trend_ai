import os
import json
import logging
from typing import List, Dict
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
from services.search_service import search_service

logger = logging.getLogger(__name__)

class TrendAgent:
    def __init__(self):
        self.llm = ChatGoogleGenerativeAI(
            model="gemini-2.5-pro",
            temperature=0.2,
            google_api_key=os.getenv("GOOGLE_API_KEY")
        )
        
    def get_daily_trends(self) -> List[Dict]:
        """
        Searches for latest trends and uses LLM to aggregate a top 20 list.
        """
        queries = [
            "January 2026 men's prom suit trends colors styles",
            "January 2026 men's wedding suit trends guest and groom",
            "2026 men's office wear fashion trends suits business casual",
            "trending men's accessories ties shoes January 2026",
            "men's fashion reddit January 2026 trends",
            "2026 male fashion influencer styles patterns"
        ]
        
        search_results = ""
        for q in queries:
            res = search_service.search(q)
            search_results += f"\nQuery: {q}\nResults: {res}\n"
            
        print(f"DEBUG: Search Results gathered (length: {len(search_results)})")

        prompt = PromptTemplate(
            template="""
            You are a fashion trend analyst for Men's Wearhouse.
            Analyze the following search results for January 2026 Men's Fashion Trends (Prom, Wedding, Office).
            
            Search Data:
            {search_data}
            
            Task:
            Identify the TOP 25 specific distinct trends with detailed pattern descriptions.
            For each trend, provide:
            1. Name
            2. Category (Suit, Shirt, Tie, Shoe, Accessory)
            3. Description/Vibe (e.g., "Vintage 70s inspired", "Modern minimalist")
            4. Popular Colors
            5. Specific Pattern Details (e.g., "Red roses on navy background", "Abstract geometric triangles", "Vintage paisley swirls", "Cherry blossom petals", "Art deco sunburst", "Tropical palm leaves")
            
            Focus on trends that include:
            - Floral patterns (specific flowers like roses, daffodils, cherry blossoms, sunflowers, lavender, peonies)
            - Artistic prints (geometric, abstract, vintage motifs, art deco)
            - Nature-inspired designs (leaves, branches, landscapes, botanical prints)
            - Cultural patterns (paisley, damask, tribal, Japanese motifs)
            - Textural details (embossed, quilted, jacquard, textured weaves)
            
            Return the output as a valid JSON list of objects. 
            Do NOT include markdown formatting (like ```json). Just the raw JSON string.
            
            Example format:
            [
                {{"name": "Rose Garden Silk Ties", "category": "Tie", "description": "Romantic vintage-inspired", "colors": ["Deep Red", "Cream"], "pattern_details": "Hand-drawn red roses with green stems on cream silk background"}}
            ]
            """,
            input_variables=["search_data"]
        )
        
        chain = prompt | self.llm
        try:
            response = chain.invoke({"search_data": search_results})
            # Clean up potential markdown code blocks if the model ignores instruction
            clean_response = response.content.strip().replace("```json", "").replace("```", "")
            trends = json.loads(clean_response)
            return trends
        except Exception as e:
            logger.error(f"Failed to generate trends: {e}")
            return []

trend_agent = TrendAgent()
