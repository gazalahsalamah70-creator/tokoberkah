"""Snif API Integration"""

import aiohttp
import json
from typing import Optional, Dict, List
from backend.config import config
from backend.logger import logger

class SnifAPI:
    """Snif API Client"""
    
    def __init__(self):
        self.base_url = config.SNIF_API_BASE_URL
        self.api_key = config.SNIF_API_KEY
        self.api_secret = config.SNIF_API_SECRET
        self.session = None
    
    async def __aenter__(self):
        self.session = aiohttp.ClientSession()
        return self
    
    async def __aexit__(self, exc_type, exc_val, exc_tb):
        await self.session.close()
    
    def _get_headers(self) -> Dict:
        """Get request headers"""
        return {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json",
            "X-API-Secret": self.api_secret,
        }
    
    async def get_product_info(self, shop_id: str, product_id: str) -> Optional[Dict]:
        """Get product information dari Shopee"""
        try:
            url = f"{self.base_url}/v1/products/{shop_id}/{product_id}"
            async with self.session.get(url, headers=self._get_headers(), timeout=aiohttp.ClientTimeout(total=30)) as resp:
                if resp.status == 200:
                    data = await resp.json()
                    logger.info(f"✅ Product info retrieved: {product_id}")
                    return data
                else:
                    logger.error(f"❌ Failed to get product info: {resp.status}")
                    return None
        except Exception as e:
            logger.error(f"❌ Error getting product info: {str(e)}")
            return None
    
    async def get_stock_status(self, shop_id: str, product_id: str, item_id: str) -> Optional[Dict]:
        """Get real-time stock status"""
        try:
            url = f"{self.base_url}/v1/stock/{shop_id}/{product_id}/{item_id}"
            async with self.session.get(url, headers=self._get_headers(), timeout=aiohttp.ClientTimeout(total=30)) as resp:
                if resp.status == 200:
                    data = await resp.json()
                    logger.info(f"✅ Stock status retrieved: {item_id}")
                    return data
                else:
                    logger.error(f"❌ Failed to get stock status: {resp.status}")
                    return None
        except Exception as e:
            logger.error(f"❌ Error getting stock status: {str(e)}")
            return None
    
    async def search_products(self, keyword: str, limit: int = 10) -> Optional[List[Dict]]:
        """Search products by keyword"""
        try:
            url = f"{self.base_url}/v1/search"
            params = {"q": keyword, "limit": limit}
            async with self.session.get(url, headers=self._get_headers(), params=params, timeout=aiohttp.ClientTimeout(total=30)) as resp:
                if resp.status == 200:
                    data = await resp.json()
                    logger.info(f"✅ Search results found: {len(data.get('items', []))}")
                    return data.get("items", [])
                else:
                    logger.error(f"❌ Search failed: {resp.status}")
                    return None
        except Exception as e:
            logger.error(f"❌ Error searching products: {str(e)}")
            return None
    
    async def get_shop_info(self, shop_id: str) -> Optional[Dict]:
        """Get shop information"""
        try:
            url = f"{self.base_url}/v1/shops/{shop_id}"
            async with self.session.get(url, headers=self._get_headers(), timeout=aiohttp.ClientTimeout(total=30)) as resp:
                if resp.status == 200:
                    data = await resp.json()
                    logger.info(f"✅ Shop info retrieved: {shop_id}")
                    return data
                else:
                    logger.error(f"❌ Failed to get shop info: {resp.status}")
                    return None
        except Exception as e:
            logger.error(f"❌ Error getting shop info: {str(e)}")
            return None
    
    async def get_price_history(self, shop_id: str, product_id: str, days: int = 30) -> Optional[List[Dict]]:
        """Get price history"""
        try:
            url = f"{self.base_url}/v1/analytics/price-history"
            params = {"shop_id": shop_id, "product_id": product_id, "days": days}
            async with self.session.get(url, headers=self._get_headers(), params=params, timeout=aiohttp.ClientTimeout(total=30)) as resp:
                if resp.status == 200:
                    data = await resp.json()
                    logger.info(f"✅ Price history retrieved for {product_id}")
                    return data.get("history", [])
                else:
                    logger.error(f"❌ Failed to get price history: {resp.status}")
                    return None
        except Exception as e:
            logger.error(f"❌ Error getting price history: {str(e)}")
            return None
    
    async def get_seller_ratings(self, shop_id: str) -> Optional[Dict]:
        """Get seller ratings and reviews"""
        try:
            url = f"{self.base_url}/v1/shops/{shop_id}/ratings"
            async with self.session.get(url, headers=self._get_headers(), timeout=aiohttp.ClientTimeout(total=30)) as resp:
                if resp.status == 200:
                    data = await resp.json()
                    logger.info(f"✅ Seller ratings retrieved: {shop_id}")
                    return data
                else:
                    logger.error(f"❌ Failed to get seller ratings: {resp.status}")
                    return None
        except Exception as e:
            logger.error(f"❌ Error getting seller ratings: {str(e)}")
            return None
    
    async def health_check(self) -> bool:
        """Check Snif API health"""
        try:
            url = f"{self.base_url}/health"
            async with self.session.get(url, headers=self._get_headers(), timeout=aiohttp.ClientTimeout(total=10)) as resp:
                if resp.status == 200:
                    logger.info("✅ Snif API is healthy")
                    return True
                else:
                    logger.error(f"❌ Snif API health check failed: {resp.status}")
                    return False
        except Exception as e:
            logger.error(f"❌ Snif API health check error: {str(e)}")
            return False

async def get_snif_api() -> SnifAPI:
    """Get Snif API instance"""
    return SnifAPI()
