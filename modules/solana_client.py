from solana.rpc.api import Client
from solana.transaction import Transaction
from solana.account import Account
from solders.pubkey import Pubkey
from solders.signature import Signature
import base58
from typing import Optional
from modules.logger import setup_logger

logger = setup_logger(__name__)

class SolanaClient:
    def __init__(self, rpc_url: str, private_key: str):
        """Initialize Solana client with RPC endpoint and private key"""
        self.client = Client(rpc_url)
        self.private_key = private_key
        
        # Decode private key from base58
        try:
            private_key_bytes = base58.b58decode(private_key)
            self.account = Account(private_key_bytes)
            self.public_key = self.account.public_key
            logger.info(f"Wallet initialized: {self.public_key}")
        except Exception as e:
            logger.error(f"Failed to initialize wallet: {e}")
            raise
    
    def get_balance(self) -> float:
        """Get SOL balance of the wallet"""
        try:
            balance = self.client.get_balance(self.public_key)
            return balance.value / 1e9  # Convert lamports to SOL
        except Exception as e:
            logger.error(f"Error getting balance: {e}")
            return 0.0
    
    def get_token_balance(self, token_account: str) -> float:
        """Get balance of a specific token account"""
        try:
            balance = self.client.get_token_account_balance(Pubkey.from_string(token_account))
            return float(balance.value.amount) / (10 ** balance.value.decimals)
        except Exception as e:
            logger.warning(f"Error getting token balance for {token_account}: {e}")
            return 0.0
    
    def get_token_info(self, token_mint: str) -> Optional[dict]:
        """Get token metadata and info"""
        try:
            mint_pubkey = Pubkey.from_string(token_mint)
            account_info = self.client.get_account_info(mint_pubkey)
            
            if account_info.value is None:
                return None
            
            return {
                "mint": token_mint,
                "owner": str(account_info.value.owner),
                "executable": account_info.value.executable,
                "lamports": account_info.value.lamports,
                "data_len": len(account_info.value.data)
            }
        except Exception as e:
            logger.warning(f"Error getting token info for {token_mint}: {e}")
            return None
    
    def send_transaction(self, transaction: Transaction) -> Optional[Signature]:
        """Send a signed transaction"""
        try:
            signature = self.client.send_transaction(transaction, self.account)
            logger.info(f"Transaction sent: {signature}")
            return signature
        except Exception as e:
            logger.error(f"Error sending transaction: {e}")
            return None
