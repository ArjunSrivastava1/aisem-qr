# app/url_validator.py
import aiohttp
import asyncio
from urllib.parse import urlparse
from typing import List, Dict
import time

class URLValidator:
    def __init__(self, timeout: int = 10, max_concurrent: int = 5):
        self.timeout = timeout
        self.max_concurrent = max_concurrent
        self.session = None

    async def __aenter__(self):
        timeout = aiohttp.ClientTimeout(total=self.timeout)
        connector = aiohttp.TCPConnector(limit=self.max_concurrent)
        self.session = aiohttp.ClientSession(timeout=timeout, connector=connector)
        return self

    async def __aexit__(self, exc_type, exc_val, exc_tb):
        if self.session:
            await self.session.close()

    async def validate_single_url(self, url: str) -> Dict:
        """Validate a single URL"""
        if not url.startswith(('http://', 'https://')):
            url = 'https://' + url

        start_time = time.time()
        try:
            async with self.session.get(url, allow_redirects=True) as response:
                response_time = time.time() - start_time
                return {
                    "url": url,
                    "valid": True,
                    "status_code": response.status,
                    "status_category": self._get_status_category(response.status),
                    "response_time": round(response_time, 2),
                    "final_url": str(response.url),  # After redirects
                    "error": None
                }
        except asyncio.TimeoutError:
            return {
                "url": url,
                "valid": False,
                "status_code": None,
                "status_category": "timeout",
                "response_time": self.timeout,
                "final_url": url,
                "error": f"Timeout after {self.timeout}s"
            }
        except aiohttp.ClientError as e:
            return {
                "url": url,
                "valid": False,
                "status_code": None,
                "status_category": "connection_error",
                "response_time": time.time() - start_time,
                "final_url": url,
                "error": str(e)
            }
        except Exception as e:
            return {
                "url": url,
                "validation": False,
                "status_code": None,
                "status_category": "error",
                "response_time": time.time() - start_time,
                "final_url": url,
                "error": f"Unexpected error: {str(e)}"
            }

    async def validate_batch(self, urls: List[str]) -> List[Dict]:
        """Validate multiple URLs concurrently"""
        tasks = [self.validate_single_url(url) for url in urls]
        results = await asyncio.gather(*tasks, return_exceptions=True)
        
        # Handle any exceptions from gather
        validated_results = []
        for result in results:
            if isinstance(result, Exception):
                validated_results.append({
                    "url": "unknown",
                    "valid": False,
                    "status_code": None,
                    "status_category": "validation_error",
                    "response_time": 0,
                    "final_url": "unknown",
                    "error": f"Validation error: {str(result)}"
                })
            else:
                validated_results.append(result)
                
        return validated_results

    def _get_status_category(self, status_code: int) -> str:
        """Categorize HTTP status codes"""
        if 200 <= status_code < 300:
            return "success"
        elif 300 <= status_code < 400:
            return "redirect"
        elif 400 <= status_code < 500:
            return "client_error"
        elif 500 <= status_code < 600:
            return "server_error"
        else:
            return "unknown"

def validate_url_sync(url: str) -> Dict:
    """Synchronous version for testing"""
    import requests
    try:
        response = requests.get(url, timeout=10, allow_redirects=True)
        return {
            "url": url,
            "valid": True,
            "status_code": response.status_code,
            "final_url": response.url
        }
    except Exception as e:
        return {
            "url": url,
            "valid": False,
            "status_code": None,
            "final_url": url,
            "error": str(e)
        }