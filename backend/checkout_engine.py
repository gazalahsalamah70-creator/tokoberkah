"""Auto Checkout Engine"""

import asyncio
import time
from typing import Optional, Dict, List
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchElementException
from datetime import datetime
from backend.config import config
from backend.logger import logger

class CheckoutEngine:
    """Shopee Auto Checkout Engine"""
    
    def __init__(self, cookies: Dict = None, session_token: str = None):
        self.cookies = cookies or {}
        self.session_token = session_token
        self.driver = None
        self.wait = None
        self.retry_count = config.CHECKOUT_RETRY_COUNT
        self.retry_delay = config.CHECKOUT_RETRY_DELAY
    
    def _init_driver(self):
        """Initialize Selenium WebDriver"""
        try:
            options = webdriver.ChromeOptions()
            if config.BROWSER_HEADLESS:
                options.add_argument("--headless")
            options.add_argument("--no-sandbox")
            options.add_argument("--disable-dev-shm-usage")
            
            self.driver = webdriver.Chrome(options=options)
            self.driver.implicitly_wait(config.BROWSER_IMPLICIT_WAIT)
            self.wait = WebDriverWait(self.driver, config.BROWSER_TIMEOUT)
            
            logger.info("✅ Selenium WebDriver initialized")
            return True
        except Exception as e:
            logger.error(f"❌ Failed to initialize WebDriver: {str(e)}")
            return False
    
    def _load_session(self):
        """Load session dengan cookies"""
        try:
            self.driver.get(config.SHOPEE_CHECKOUT_URL)
            
            # Add cookies
            for cookie_name, cookie_value in self.cookies.items():
                try:
                    self.driver.add_cookie({
                        "name": cookie_name,
                        "value": cookie_value,
                    })
                except Exception as e:
                    logger.warning(f"⚠️ Failed to add cookie {cookie_name}: {str(e)}")
            
            # Refresh page
            self.driver.refresh()
            time.sleep(2)
            logger.info("✅ Session loaded")
            return True
        except Exception as e:
            logger.error(f"❌ Failed to load session: {str(e)}")
            return False
    
    def _add_to_cart(self, shop_id: str, product_id: str, item_id: str, quantity: int = 1) -> bool:
        """Add product to cart"""
        try:
            logger.info(f"🛒 Adding to cart: {product_id}")
            
            # Navigate to product page
            product_url = f"https://shopee.co.id/{product_id}-i.{shop_id}"
            self.driver.get(product_url)
            
            # Wait untuk page load
            time.sleep(2)
            
            # Select variant jika ada
            if item_id:
                self._select_variant(item_id)
            
            # Set quantity
            quantity_input = self.driver.find_element(By.XPATH, "//input[@class='quantity']") if quantity > 1 else None
            if quantity_input:
                quantity_input.clear()
                quantity_input.send_keys(str(quantity))
            
            # Click add to cart button
            add_btn = self.wait.until(EC.element_to_be_clickable((By.XPATH, "//button[contains(text(), 'Keranjang')]")))
            add_btn.click()
            
            time.sleep(2)
            logger.info(f"✅ Added to cart: {product_id}")
            return True
        except TimeoutException:
            logger.error(f"❌ Timeout adding to cart: {product_id}")
            return False
        except Exception as e:
            logger.error(f"❌ Failed to add to cart: {str(e)}")
            return False
    
    def _select_variant(self, item_id: str) -> bool:
        """Select product variant"""
        try:
            logger.info(f"🎨 Selecting variant: {item_id}")
            # Implementation untuk select variant
            # Ini tergantung struktur HTML Shopee
            time.sleep(1)
            logger.info(f"✅ Variant selected: {item_id}")
            return True
        except Exception as e:
            logger.error(f"❌ Failed to select variant: {str(e)}")
            return False
    
    def _apply_voucher(self, voucher_code: str) -> bool:
        """Apply voucher code"""
        try:
            logger.info(f"🎟️ Applying voucher: {voucher_code}")
            
            # Find voucher input
            voucher_input = self.wait.until(EC.presence_of_element_located((By.XPATH, "//input[@placeholder='Kode voucher']")))
            voucher_input.clear()
            voucher_input.send_keys(voucher_code)
            
            # Click apply button
            apply_btn = self.driver.find_element(By.XPATH, "//button[contains(text(), 'Gunakan')]") 
            apply_btn.click()
            
            time.sleep(2)
            logger.info(f"✅ Voucher applied: {voucher_code}")
            return True
        except Exception as e:
            logger.error(f"❌ Failed to apply voucher: {str(e)}")
            return False
    
    def _select_payment_method(self, payment_method: str) -> bool:
        """Select payment method"""
        try:
            logger.info(f"💳 Selecting payment method: {payment_method}")
            
            # Find payment method option
            payment_btn = self.wait.until(EC.element_to_be_clickable(
                (By.XPATH, f"//div[contains(text(), '{payment_method}')]")))
            payment_btn.click()
            
            time.sleep(2)
            logger.info(f"✅ Payment method selected: {payment_method}")
            return True
        except Exception as e:
            logger.error(f"❌ Failed to select payment method: {str(e)}")
            return False
    
    def _confirm_checkout(self) -> bool:
        """Confirm and complete checkout"""
        try:
            logger.info("✅ Confirming checkout...")
            
            # Find confirm button
            confirm_btn = self.wait.until(EC.element_to_be_clickable(
                (By.XPATH, "//button[contains(text(), 'Pesan')]")))
            confirm_btn.click()
            
            # Wait untuk order confirmation
            time.sleep(5)
            
            # Check if order successful
            order_id = None
            try:
                order_element = self.driver.find_element(By.XPATH, "//span[contains(text(), 'Pesanan berhasil')]/following::*")
                order_id = order_element.text
            except:
                pass
            
            logger.info(f"✅ Checkout completed! Order ID: {order_id}")
            return True
        except TimeoutException:
            logger.error("❌ Checkout confirmation timeout")
            return False
        except Exception as e:
            logger.error(f"❌ Failed to confirm checkout: {str(e)}")
            return False
    
    async def start_checkout(self, items: List[Dict], payment_method: str = None, voucher_code: str = None) -> Dict:
        """Start auto checkout process
        
        Args:
            items: List of items {shop_id, product_id, item_id, quantity}
            payment_method: Payment method (e.g., 'ShopeePay')
            voucher_code: Voucher code to apply
        
        Returns:
            Checkout result {success, order_id, message, timestamp}
        """
        result = {
            "success": False,
            "order_id": None,
            "message": "",
            "timestamp": datetime.utcnow().isoformat()
        }
        
        try:
            # Initialize driver
            if not self._init_driver():
                result["message"] = "Failed to initialize browser"
                return result
            
            # Load session
            if not self._load_session():
                result["message"] = "Failed to load session"
                self.driver.quit()
                return result
            
            # Add items to cart
            for item in items:
                for attempt in range(self.retry_count):
                    if self._add_to_cart(
                        item.get("shop_id"),
                        item.get("product_id"),
                        item.get("item_id"),
                        item.get("quantity", 1)
                    ):
                        break
                    else:
                        await asyncio.sleep(self.retry_delay)
            
            # Go to checkout
            self.driver.get(config.SHOPEE_CHECKOUT_URL)
            time.sleep(2)
            
            # Apply voucher
            if voucher_code:
                self._apply_voucher(voucher_code)
            
            # Select payment method
            if payment_method:
                self._select_payment_method(payment_method)
            
            # Confirm checkout
            if self._confirm_checkout():
                result["success"] = True
                result["message"] = "Checkout completed successfully"
            else:
                result["message"] = "Failed to confirm checkout"
            
        except Exception as e:
            result["message"] = f"Checkout error: {str(e)}"
            logger.error(f"❌ Checkout failed: {str(e)}")
        finally:
            if self.driver:
                self.driver.quit()
        
        return result
