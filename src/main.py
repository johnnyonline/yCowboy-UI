"""Main FastHTML application entry point"""

from fasthtml.common import *
import json

# Contract addresses (same for all markets)
FACTORY_ADDRESS = "0x2bc033a03f4a3114158215CFD5Aa3784738f72aC"
VAULT_ADDRESS = "0xc3BD0A2193c8F027B82ddE3611D18589ef3f62a9"
USDC_ADDRESS = "0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913"  # USDC on Base
MULTICALL_ADDRESS = "0xcA11bde05977b3631167028862bE2a173976CA11"  # Multicall3 on all chains

# Markets configuration
MARKETS = [
    {
        "id": "morpho-5m-2026",
        "description": "Morpho Exploited for $5M or more in 2026?",
        "want": "0xeF184a56276e126F79D1fdae072DF742e76D2381",
        "poolId": "0x8fa5a53fa3db872c0ee9c56a776b4c156c91724be2d2dc8c40529685074560bd"
    },
    {
        "id": "agi-2028",
        "description": "AGI before 2028?",
        "want": "0xa25f6553aD0178d574e810F81d8C51Ebac6d6829",
        "poolId": "0x49e723082ca146fa2af4ae8fac4e4d34ef2a58164ee3358d15515ebc7265cbc4"
    },
    {
        "id": "eth-flip",
        "description": "Ethereum 6 Second Block Times In 2026?",
        "want": "0xabcdef1234567890abcdef1234567890abcdef12",
        "poolId": "0xabcdef1234567890abcdef1234567890abcdef1234567890abcdef1234567890"
    },
]

# Factory ABI (minimal for newCowboyVault + deployments + events)
FACTORY_ABI = json.dumps([
    {
        "inputs": [
            {"name": "_vault", "type": "address"},
            {"name": "_depositor", "type": "address"},
            {"name": "_want", "type": "address"},
            {"name": "_poolId", "type": "bytes32"}
        ],
        "name": "newCowboyVault",
        "outputs": [{"name": "", "type": "address"}],
        "stateMutability": "nonpayable",
        "type": "function"
    },
    {
        "inputs": [
            {"name": "_depositor", "type": "address"},
            {"name": "_poolId", "type": "bytes32"}
        ],
        "name": "deployments",
        "outputs": [{"name": "", "type": "address"}],
        "stateMutability": "view",
        "type": "function"
    },
    {
        "anonymous": False,
        "inputs": [
            {"indexed": True, "name": "strategy", "type": "address"},
            {"indexed": True, "name": "vault", "type": "address"},
            {"indexed": True, "name": "rewardToken", "type": "address"}
        ],
        "name": "NewCowboyVault",
        "type": "event"
    }
])

# Strategy ABI (for vault info + report + redeem)
STRATEGY_ABI = json.dumps([
    {
        "inputs": [],
        "name": "totalAssets",
        "outputs": [{"name": "", "type": "uint256"}],
        "stateMutability": "view",
        "type": "function"
    },
    {
        "inputs": [],
        "name": "balanceOfAsset",
        "outputs": [{"name": "", "type": "uint256"}],
        "stateMutability": "view",
        "type": "function"
    },
    {
        "inputs": [{"name": "account", "type": "address"}],
        "name": "balanceOf",
        "outputs": [{"name": "", "type": "uint256"}],
        "stateMutability": "view",
        "type": "function"
    },
    {
        "inputs": [],
        "name": "YEETER",
        "outputs": [{"name": "", "type": "address"}],
        "stateMutability": "view",
        "type": "function"
    },
    {
        "inputs": [],
        "name": "report",
        "outputs": [
            {"name": "profit", "type": "uint256"},
            {"name": "loss", "type": "uint256"}
        ],
        "stateMutability": "nonpayable",
        "type": "function"
    },
    {
        "inputs": [
            {"name": "shares", "type": "uint256"},
            {"name": "receiver", "type": "address"},
            {"name": "owner", "type": "address"}
        ],
        "name": "redeem",
        "outputs": [{"name": "", "type": "uint256"}],
        "stateMutability": "nonpayable",
        "type": "function"
    }
])

# Yeeter ABI (for want token + rescue)
YEETER_ABI = json.dumps([
    {
        "inputs": [],
        "name": "want",
        "outputs": [{"name": "", "type": "address"}],
        "stateMutability": "view",
        "type": "function"
    },
    {
        "inputs": [{"name": "_token", "type": "address"}],
        "name": "rescue",
        "outputs": [],
        "stateMutability": "nonpayable",
        "type": "function"
    }
])

# Vault ABI (for deposit/withdraw)
VAULT_ABI = json.dumps([
    {
        "inputs": [
            {"name": "assets", "type": "uint256"},
            {"name": "receiver", "type": "address"}
        ],
        "name": "deposit",
        "outputs": [{"name": "shares", "type": "uint256"}],
        "stateMutability": "nonpayable",
        "type": "function"
    },
    {
        "inputs": [
            {"name": "assets", "type": "uint256"},
            {"name": "receiver", "type": "address"},
            {"name": "owner", "type": "address"}
        ],
        "name": "withdraw",
        "outputs": [{"name": "shares", "type": "uint256"}],
        "stateMutability": "nonpayable",
        "type": "function"
    }
])

# ERC20 ABI (minimal for balanceOf + approve + allowance)
ERC20_ABI = json.dumps([
    {
        "inputs": [{"name": "account", "type": "address"}],
        "name": "balanceOf",
        "outputs": [{"name": "", "type": "uint256"}],
        "stateMutability": "view",
        "type": "function"
    },
    {
        "inputs": [],
        "name": "decimals",
        "outputs": [{"name": "", "type": "uint8"}],
        "stateMutability": "view",
        "type": "function"
    },
    {
        "inputs": [
            {"name": "spender", "type": "address"},
            {"name": "value", "type": "uint256"}
        ],
        "name": "approve",
        "outputs": [{"name": "", "type": "bool"}],
        "stateMutability": "nonpayable",
        "type": "function"
    },
    {
        "inputs": [
            {"name": "owner", "type": "address"},
            {"name": "spender", "type": "address"}
        ],
        "name": "allowance",
        "outputs": [{"name": "", "type": "uint256"}],
        "stateMutability": "view",
        "type": "function"
    }
])

# Multicall3 ABI (for batching calls)
MULTICALL_ABI = json.dumps([
    {
        "inputs": [
            {
                "components": [
                    {"name": "target", "type": "address"},
                    {"name": "allowFailure", "type": "bool"},
                    {"name": "callData", "type": "bytes"}
                ],
                "name": "calls",
                "type": "tuple[]"
            }
        ],
        "name": "aggregate3",
        "outputs": [
            {
                "components": [
                    {"name": "success", "type": "bool"},
                    {"name": "returnData", "type": "bytes"}
                ],
                "name": "returnData",
                "type": "tuple[]"
            }
        ],
        "stateMutability": "payable",
        "type": "function"
    }
])

STYLES = """
*, *::before, *::after {
    margin: 0;
    padding: 0;
    box-sizing: border-box;
}

html {
    width: 100vw;
    min-height: 100vh;
    background-color: #ffffff;
    background-image: url('/static/background.png');
    background-repeat: no-repeat;
    background-position: right center;
    background-attachment: fixed;
    background-size: contain;
    overflow-x: hidden;
}

body {
    font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
    min-height: 100vh;
    padding: 40px;
    margin: 0 !important;
    background: transparent;
}

main {
    margin: 0;
    padding: 0;
    max-width: none;
}

.container {
    max-width: 800px;
    margin: 0;
    padding: 0;
}

.header {
    display: flex;
    align-items: center;
    gap: 12px;
    margin-bottom: 16px;
}

.header-icon {
    width: 32px;
    height: auto;
}

.header h1 {
    font-size: 28px;
    font-weight: 600;
    color: #1a1a1a;
}

.subtitle {
    font-size: 18px;
    color: #333;
    margin-bottom: 32px;
    line-height: 1.5;
}

.subtitle strong {
    font-weight: 600;
}

.card {
    background: rgba(255, 255, 255, 0.95);
    border: 1px solid #e0e0e0;
    border-radius: 12px;
    padding: 24px;
    margin-bottom: 20px;
}

.card-title {
    font-size: 18px;
    font-weight: 600;
    color: #1a1a1a;
    margin-bottom: 20px;
}

.card-content {
    display: flex;
    gap: 40px;
}

.card-left {
    flex: 1;
}

.card-right {
    flex: 1;
}

.form-label {
    font-size: 14px;
    color: #666;
    margin-bottom: 8px;
    display: block;
}

.search-input {
    width: 100%;
    padding: 12px 16px;
    border: 1px solid #ddd;
    border-radius: 8px;
    font-size: 14px;
    color: #333;
    background: white;
    margin-bottom: 16px;
    cursor: pointer;
}

.search-input option {
    padding: 12px;
}

.btn {
    padding: 12px 24px;
    border-radius: 8px;
    font-size: 14px;
    font-weight: 500;
    cursor: pointer;
    border: 2px solid transparent;
    transition: all 0.2s;
}

.btn-primary {
    background: #7c3aed;
    color: white;
    border-color: #7c3aed;
}

.btn-primary:hover {
    background: #6d28d9;
    border-color: #6d28d9;
}

.btn-outline {
    background: white;
    color: #333;
    border-color: #ddd;
}

.btn-outline:hover {
    border-color: #7c3aed;
    color: #7c3aed;
}

.btn-outline-danger {
    background: white;
    color: #7c3aed;
    border-color: #7c3aed;
}

.btn-outline-danger:hover {
    background: #7c3aed;
    color: white;
}

.vault-info-title {
    font-size: 16px;
    font-weight: 600;
    color: #1a1a1a;
    margin-bottom: 12px;
}

.vault-address {
    display: flex;
    align-items: center;
    gap: 8px;
    font-size: 14px;
    color: #333;
    margin-bottom: 12px;
}

.vault-address code {
    font-family: monospace;
    background: none;
}

.copy-btn {
    background: none;
    border: none;
    cursor: pointer;
    padding: 4px;
    color: #666;
}

.selected-market-label {
    font-size: 14px;
    color: #666;
    margin-bottom: 4px;
}

.selected-market {
    font-size: 14px;
    color: #333;
    display: flex;
    align-items: center;
    gap: 8px;
}

.checkmark {
    color: #7c3aed;
}

.action-row {
    display: flex;
    align-items: center;
    gap: 20px;
    margin-bottom: 16px;
}

.action-row:last-child {
    margin-bottom: 0;
}

.action-btn {
    min-width: 160px;
    text-align: center;
}

.action-description {
    flex: 1;
    font-size: 14px;
    color: #666;
    line-height: 1.5;
}

.action-description strong {
    color: #333;
}

.action-input-group {
    display: flex;
    gap: 12px;
    align-items: center;
}

.action-input {
    width: 160px;
    padding: 10px 14px;
    border: 1px solid #ddd;
    border-radius: 8px;
    font-size: 14px;
    color: #333;
}

.action-input:focus {
    outline: none;
    border-color: #7c3aed;
}

.vault-list {
    display: flex;
    flex-direction: column;
    gap: 12px;
}

.vault-item {
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 16px;
    background: #f9f9f9;
    border: 1px solid #e0e0e0;
    border-radius: 8px;
    cursor: pointer;
    transition: all 0.2s;
    text-decoration: none;
    color: inherit;
}

.vault-item:hover {
    border-color: #7c3aed;
    background: #f5f3ff;
}

.vault-item-info {
    display: flex;
    flex-direction: column;
    gap: 4px;
}

.vault-item-market {
    font-size: 14px;
    font-weight: 500;
    color: #1a1a1a;
}

.vault-item-address {
    font-size: 12px;
    color: #666;
    font-family: monospace;
}

.vault-item-arrow {
    color: #999;
    font-size: 18px;
}

.empty-state {
    text-align: center;
    padding: 32px;
    color: #666;
    font-size: 14px;
}

.back-link {
    display: inline-flex;
    align-items: center;
    gap: 8px;
    color: #7c3aed;
    text-decoration: none;
    font-size: 14px;
    margin-top: 20px;
}

.back-link:hover {
    text-decoration: underline;
}

.vault-stats {
    display: flex;
    gap: 40px;
}

.vault-stat {
    display: flex;
    flex-direction: column;
    gap: 4px;
}

.vault-stat-label {
    font-size: 14px;
    color: #666;
}

.vault-stat-value {
    font-size: 24px;
    font-weight: 600;
    color: #1a1a1a;
}

.vault-meta {
    margin-bottom: 20px;
    padding-bottom: 20px;
    border-bottom: 1px solid #e0e0e0;
}

.vault-meta-item {
    font-size: 14px;
    color: #666;
    margin-bottom: 8px;
}

.vault-meta-item:last-child {
    margin-bottom: 0;
}

.vault-meta-item strong {
    color: #333;
}

.wallet-box {
    display: flex;
    align-items: center;
    justify-content: space-between;
    background: rgba(255, 255, 255, 0.95);
    border: 1px solid #e0e0e0;
    border-radius: 12px;
    padding: 16px 24px;
    margin-bottom: 20px;
}

.wallet-status-text {
    font-size: 14px;
    color: #666;
}

.wallet-address {
    font-size: 14px;
    color: #333;
    font-family: monospace;
}

.connect-btn {
    padding: 10px 20px;
    border-radius: 8px;
    font-size: 14px;
    font-weight: 500;
    cursor: pointer;
    border: 2px solid #7c3aed;
    background: #7c3aed;
    color: white;
    transition: all 0.2s;
}

.connect-btn:hover {
    background: #6d28d9;
    border-color: #6d28d9;
}

.disconnect-btn {
    padding: 8px 16px;
    border-radius: 6px;
    font-size: 12px;
    cursor: pointer;
    border: 1px solid #ddd;
    background: white;
    color: #666;
    margin-left: 12px;
}

.disconnect-btn:hover {
    border-color: #e53e3e;
    color: #e53e3e;
}

.btn:disabled {
    opacity: 0.5;
    cursor: not-allowed;
}

.btn.loading {
    position: relative;
    color: transparent;
}

.btn.loading::after {
    content: "";
    position: absolute;
    width: 16px;
    height: 16px;
    top: 50%;
    left: 50%;
    margin-left: -8px;
    margin-top: -8px;
    border: 2px solid #fff;
    border-radius: 50%;
    border-top-color: transparent;
    animation: spin 0.8s linear infinite;
}

@keyframes spin {
    to { transform: rotate(360deg); }
}
"""

def get_wallet_script(strategy_address: str = None):
    return Script(f"""
// Contract config
window.FACTORY_ADDRESS = '{FACTORY_ADDRESS}';
window.VAULT_ADDRESS = '{VAULT_ADDRESS}';
window.USDC_ADDRESS = '{USDC_ADDRESS}';
window.MULTICALL_ADDRESS = '{MULTICALL_ADDRESS}';
window.FACTORY_ABI = {FACTORY_ABI};
window.STRATEGY_ABI = {STRATEGY_ABI};
window.YEETER_ABI = {YEETER_ABI};
window.VAULT_ABI = {VAULT_ABI};
window.ERC20_ABI = {ERC20_ABI};
window.MULTICALL_ABI = {MULTICALL_ABI};
window.MARKETS = {json.dumps(MARKETS)};
window.CURRENT_STRATEGY = {'null' if not strategy_address else f"'{strategy_address}'"};

// Base network config
const BASE_CHAIN_ID = 8453;
const BASE_CHAIN_ID_HEX = '0x2105';
const BASE_NETWORK = {{
    chainId: BASE_CHAIN_ID_HEX,
    chainName: 'Base',
    nativeCurrency: {{
        name: 'ETH',
        symbol: 'ETH',
        decimals: 18
    }},
    rpcUrls: ['https://mainnet.base.org'],
    blockExplorerUrls: ['https://basescan.org']
}};

// Ensure user is on Base network
async function ensureBaseNetwork() {{
    if (!window.ethereum) return false;

    try {{
        const chainId = await window.ethereum.request({{ method: 'eth_chainId' }});
        const currentChainId = parseInt(chainId, 16);

        if (currentChainId === BASE_CHAIN_ID) {{
            return true;
        }}

        // Try to switch to Base
        try {{
            await window.ethereum.request({{
                method: 'wallet_switchEthereumChain',
                params: [{{ chainId: BASE_CHAIN_ID_HEX }}]
            }});
            return true;
        }} catch (switchError) {{
            // Chain not added, try to add it
            if (switchError.code === 4902) {{
                await window.ethereum.request({{
                    method: 'wallet_addEthereumChain',
                    params: [BASE_NETWORK]
                }});
                return true;
            }}
            throw switchError;
        }}
    }} catch (err) {{
        console.error('Failed to switch to Base network:', err);
        alert('Please switch to Base network in your wallet to continue.');
        return false;
    }}
}}

// Wallet connection
async function connectWallet() {{
    try {{
        const providerOptions = {{}};
        const web3Modal = new window.Web3Modal.default({{
            cacheProvider: true,
            providerOptions,
        }});

        const provider = await web3Modal.connect();
        const web3 = new window.Web3(provider);
        const accounts = await web3.eth.getAccounts();
        const account = accounts[0];

        window.currentAccount = account;
        window.web3 = web3;
        localStorage.setItem('walletConnected', 'true');
        localStorage.setItem('connectedAccount', account);

        updateWalletUI(account);
        setupProviderListeners(provider);
    }} catch (err) {{
        console.error('Wallet connection failed:', err);
    }}
}}

function setupProviderListeners(provider) {{
    provider.on("accountsChanged", (accounts) => {{
        if (accounts.length === 0) {{
            disconnectWallet();
        }} else {{
            window.currentAccount = accounts[0];
            localStorage.setItem('connectedAccount', accounts[0]);
            updateWalletUI(accounts[0]);
        }}
    }});

    provider.on("disconnect", () => {{
        disconnectWallet();
    }});
}}

function disconnectWallet() {{
    window.currentAccount = null;
    localStorage.removeItem('walletConnected');
    localStorage.removeItem('connectedAccount');

    const web3Modal = new window.Web3Modal.default({{ cacheProvider: true }});
    web3Modal.clearCachedProvider();

    updateWalletUI(null);
}}

function updateWalletUI(account) {{
    const walletBox = document.getElementById('walletStatusBox');
    if (!walletBox) return;

    if (account) {{
        walletBox.style.display = 'none';
    }} else {{
        walletBox.style.display = 'flex';
        walletBox.innerHTML = `
            <span class="wallet-status-text">Connect your wallet to get started</span>
            <button class="connect-btn" onclick="connectWallet()">Connect Wallet</button>
        `;
    }}
}}

// Auto-reconnect on page load
document.addEventListener("DOMContentLoaded", async () => {{
    const wasConnected = localStorage.getItem('walletConnected');
    if (wasConnected === 'true') {{
        try {{
            const web3Modal = new window.Web3Modal.default({{
                cacheProvider: true,
                providerOptions: {{}},
            }});

            if (web3Modal.cachedProvider) {{
                const provider = await web3Modal.connect();
                const web3 = new window.Web3(provider);
                const accounts = await web3.eth.getAccounts();

                if (accounts && accounts.length > 0) {{
                    window.currentAccount = accounts[0];
                    window.web3 = web3;
                    updateWalletUI(accounts[0]);
                    setupProviderListeners(provider);
                }}
            }}
        }} catch (err) {{
            console.error('Auto-reconnect failed:', err);
            updateWalletUI(null);
        }}
    }}
}});

// Deploy vault function
async function deployVault() {{
    if (!window.currentAccount) {{
        alert('Please connect your wallet first');
        return;
    }}

    const marketSelect = document.getElementById('marketSelect');
    const selectedMarketId = marketSelect.value;

    if (!selectedMarketId) {{
        alert('Please select a market first');
        return;
    }}

    const market = window.MARKETS.find(m => m.id === selectedMarketId);
    if (!market) {{
        alert('Invalid market selected');
        return;
    }}

    const btn = document.getElementById('deployVaultBtn');

    try {{
        btn.disabled = true;
        btn.classList.add('loading');

        // Ensure user is on Base network before sending tx
        const onBase = await ensureBaseNetwork();
        if (!onBase) {{
            btn.disabled = false;
            btn.classList.remove('loading');
            return;
        }}

        const web3 = new window.Web3(window.ethereum);
        const factoryContract = new web3.eth.Contract(
            window.FACTORY_ABI,
            window.FACTORY_ADDRESS
        );

        const tx = await factoryContract.methods.newCowboyVault(
            window.VAULT_ADDRESS,
            window.currentAccount,
            market.want,
            market.poolId
        ).send({{ from: window.currentAccount }});

        console.log('Vault deployed:', tx);
        alert('Vault deployed successfully! Transaction: ' + tx.transactionHash);

        // Refresh the page to show new vault
        window.location.reload();
    }} catch (err) {{
        console.error('Deploy failed:', err);
        if (err.code !== 4001 && err.code !== 'ACTION_REJECTED') {{
            alert('Deploy failed: ' + (err.message || err));
        }}
    }} finally {{
        btn.disabled = false;
        btn.classList.remove('loading');
    }}
}}

// Fetch user's deployed vaults
async function fetchUserVaults() {{
    const vaultsList = document.getElementById('vaultsList');
    if (!vaultsList) return;

    if (!window.currentAccount) {{
        vaultsList.innerHTML = '<p class="empty-state">Connect your wallet to see your vaults</p>';
        return;
    }}

    try {{
        // Ensure we're on Base for reading data
        const onBase = await ensureBaseNetwork();
        if (!onBase) {{
            vaultsList.innerHTML = '<p class="empty-state">Please switch to Base network</p>';
            return;
        }}

        const web3 = new window.Web3(window.ethereum);
        const factoryContract = new web3.eth.Contract(
            window.FACTORY_ABI,
            window.FACTORY_ADDRESS
        );

        // Check deployment for each market
        const userVaults = [];
        for (const market of window.MARKETS) {{
            const strategyAddress = await factoryContract.methods.deployments(
                window.currentAccount,
                market.poolId
            ).call();

            if (strategyAddress && strategyAddress !== '0x0000000000000000000000000000000000000000') {{
                userVaults.push({{
                    strategyAddress: strategyAddress,
                    market: market
                }});
            }}
        }}

        if (userVaults.length === 0) {{
            vaultsList.innerHTML = '<p class="empty-state">No vaults deployed yet. Deploy your first vault above!</p>';
            return;
        }}

        // Render vaults
        let html = '';
        for (const vault of userVaults) {{
            const shortAddr = vault.strategyAddress.slice(0, 6) + '...' + vault.strategyAddress.slice(-4);
            html += `
                <a href="/vault/${{vault.strategyAddress}}" class="vault-item">
                    <div class="vault-item-info">
                        <span class="vault-item-market">${{vault.market.description}}</span>
                        <span class="vault-item-address">${{shortAddr}}</span>
                    </div>
                    <span class="vault-item-arrow">→</span>
                </a>
            `;
        }}
        vaultsList.innerHTML = html;

    }} catch (err) {{
        console.error('Failed to fetch vaults:', err);
        console.error('Error details:', err.message);
        vaultsList.innerHTML = '<p class="empty-state">Error loading vaults: ' + (err.message || err) + '</p>';
    }}
}}

// Refresh vaults when wallet connects
const originalUpdateWalletUI = updateWalletUI;
updateWalletUI = function(account) {{
    originalUpdateWalletUI(account);
    fetchUserVaults();
    checkAllowance();
}};

// Initial fetch on page load
document.addEventListener("DOMContentLoaded", () => {{
    setTimeout(fetchUserVaults, 500);
    setTimeout(fetchVaultInfo, 500);
    setTimeout(checkAllowance, 600);
}});

// Fetch vault info for vault detail page using Multicall
async function fetchVaultInfo() {{
    if (!window.CURRENT_STRATEGY) return;

    const walletBalance = document.getElementById('walletBalance');
    const amountDeposited = document.getElementById('amountDeposited');
    const claimableYield = document.getElementById('claimableYield');
    const trueMarketsTokens = document.getElementById('trueMarketsTokens');
    const vaultMarket = document.getElementById('vaultMarket');

    if (!amountDeposited || !claimableYield || !trueMarketsTokens) return;

    if (!window.ethereum) {{
        console.log('No ethereum provider');
        return;
    }}

    try {{
        const onBase = await ensureBaseNetwork();
        if (!onBase) {{
            console.log('Not on Base network');
            return;
        }}

        const web3 = new window.Web3(window.ethereum);
        const multicall = new web3.eth.Contract(window.MULTICALL_ABI, window.MULTICALL_ADDRESS);

        // Encode call data for first batch
        const strategy = new web3.eth.Contract(window.STRATEGY_ABI, window.CURRENT_STRATEGY);
        const usdc = new web3.eth.Contract(window.ERC20_ABI, window.USDC_ADDRESS);

        const calls1 = [
            {{ target: window.CURRENT_STRATEGY, allowFailure: false, callData: strategy.methods.totalAssets().encodeABI() }},
            {{ target: window.CURRENT_STRATEGY, allowFailure: false, callData: strategy.methods.balanceOfAsset().encodeABI() }},
            {{ target: window.CURRENT_STRATEGY, allowFailure: false, callData: strategy.methods.YEETER().encodeABI() }},
        ];

        // Add user balance call if connected
        if (window.currentAccount) {{
            calls1.push({{ target: window.USDC_ADDRESS, allowFailure: false, callData: usdc.methods.balanceOf(window.currentAccount).encodeABI() }});
        }}

        // First multicall: get strategy data + yeeter address
        const results1 = await multicall.methods.aggregate3(calls1).call();

        // Decode results
        const totalAssets = web3.eth.abi.decodeParameter('uint256', results1[0].returnData);
        const balanceOfAsset = web3.eth.abi.decodeParameter('uint256', results1[1].returnData);
        const yeeterAddress = web3.eth.abi.decodeParameter('address', results1[2].returnData);

        let userUsdcBalance = '0';
        if (window.currentAccount && results1[3]) {{
            userUsdcBalance = web3.eth.abi.decodeParameter('uint256', results1[3].returnData);
        }}

        // Second multicall: get want address from yeeter
        const yeeter = new web3.eth.Contract(window.YEETER_ABI, yeeterAddress);
        const calls2 = [
            {{ target: yeeterAddress, allowFailure: false, callData: yeeter.methods.want().encodeABI() }},
        ];

        const results2 = await multicall.methods.aggregate3(calls2).call();
        const wantAddress = web3.eth.abi.decodeParameter('address', results2[0].returnData);

        // Third multicall: get want token balance and decimals
        const wantToken = new web3.eth.Contract(window.ERC20_ABI, wantAddress);
        const calls3 = [
            {{ target: wantAddress, allowFailure: false, callData: wantToken.methods.balanceOf(yeeterAddress).encodeABI() }},
            {{ target: wantAddress, allowFailure: false, callData: wantToken.methods.decimals().encodeABI() }},
        ];

        const results3 = await multicall.methods.aggregate3(calls3).call();
        const trueMarketsBalance = web3.eth.abi.decodeParameter('uint256', results3[0].returnData);
        const decimals = web3.eth.abi.decodeParameter('uint8', results3[1].returnData);

        // Format values
        const usdcDecimals = 6;
        const formatUsdc = (val) => {{
            const num = parseFloat(val) / Math.pow(10, usdcDecimals);
            return num.toLocaleString('en-US', {{ minimumFractionDigits: 2, maximumFractionDigits: 2 }});
        }};

        const formatToken = (val, dec) => {{
            const num = parseFloat(val) / Math.pow(10, parseInt(dec));
            return num.toLocaleString('en-US', {{ minimumFractionDigits: 2, maximumFractionDigits: 6 }});
        }};

        // Update UI
        if (walletBalance && window.currentAccount) {{
            walletBalance.textContent = formatUsdc(userUsdcBalance) + ' USDC';
        }}
        amountDeposited.textContent = formatUsdc(totalAssets) + ' USDC';
        claimableYield.textContent = formatUsdc(balanceOfAsset) + ' USDC';
        trueMarketsTokens.textContent = formatToken(trueMarketsBalance, decimals);

        // Try to find market description
        const market = window.MARKETS.find(m => m.want.toLowerCase() === wantAddress.toLowerCase());
        if (market && vaultMarket) {{
            vaultMarket.textContent = market.description;
        }} else if (vaultMarket) {{
            vaultMarket.textContent = 'Unknown Market';
        }}

    }} catch (err) {{
        console.error('Failed to fetch vault info:', err);
        console.error('Error details:', err.message);
        if (walletBalance) walletBalance.textContent = 'Error';
        amountDeposited.textContent = 'Error';
        claimableYield.textContent = 'Error';
        trueMarketsTokens.textContent = 'Error';
    }}
}}

// Max uint256 constant
const MAX_UINT256 = '0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff';
// 1 million USDC (6 decimals)
const MIN_ALLOWANCE = '1000000000000';

// Check if USDC is approved for strategy
async function checkAllowance() {{
    if (!window.currentAccount || !window.CURRENT_STRATEGY) return;

    const btn = document.getElementById('depositBtn');
    if (!btn) return;

    try {{
        const web3 = new window.Web3(window.ethereum);
        const usdc = new web3.eth.Contract(window.ERC20_ABI, window.USDC_ADDRESS);

        const allowance = await usdc.methods.allowance(
            window.currentAccount,
            window.CURRENT_STRATEGY
        ).call();

        // Check if allowance is more than 1 million USDC
        const isApproved = BigInt(allowance) >= BigInt(MIN_ALLOWANCE);

        btn.textContent = isApproved ? 'Deposit' : 'Approve';
        window.isApproved = isApproved;
    }} catch (err) {{
        console.error('Failed to check allowance:', err);
    }}
}}

// Deposit to vault (entire USDC balance) or Approve
async function depositToVault() {{
    if (!window.currentAccount) {{
        alert('Please connect your wallet first');
        return;
    }}

    if (!window.CURRENT_STRATEGY) {{
        alert('No strategy found');
        return;
    }}

    const btn = document.getElementById('depositBtn');

    try {{
        btn.disabled = true;
        btn.classList.add('loading');

        const onBase = await ensureBaseNetwork();
        if (!onBase) return;

        const web3 = new window.Web3(window.ethereum);
        const usdc = new web3.eth.Contract(window.ERC20_ABI, window.USDC_ADDRESS);

        // Check allowance
        const allowance = await usdc.methods.allowance(
            window.currentAccount,
            window.CURRENT_STRATEGY
        ).call();

        // Check if allowance is more than 1 million USDC
        const isApproved = BigInt(allowance) >= BigInt(MIN_ALLOWANCE);

        if (!isApproved) {{
            // Need to approve first
            console.log('Approving USDC spend...');
            await usdc.methods.approve(
                window.CURRENT_STRATEGY,
                MAX_UINT256
            ).send({{ from: window.currentAccount }});
            console.log('Approval successful');

            // Update button text
            btn.textContent = 'Deposit';
            window.isApproved = true;
            alert('Approval successful! Click Deposit to continue.');
            return;
        }}

        // Get user's USDC balance
        const balance = await usdc.methods.balanceOf(window.currentAccount).call();

        if (balance === '0') {{
            alert('No USDC balance to deposit');
            return;
        }}

        // Deposit to strategy
        const strategy = new web3.eth.Contract(window.VAULT_ABI, window.CURRENT_STRATEGY);

        const tx = await strategy.methods.deposit(
            balance,
            window.currentAccount
        ).send({{ from: window.currentAccount }});

        console.log('Deposit successful:', tx);
        alert('Deposit successful!');
        window.location.reload();

    }} catch (err) {{
        console.error('Deposit failed:', err);
        if (err.code !== 4001 && err.code !== 'ACTION_REJECTED') {{
            alert('Deposit failed: ' + (err.message || err));
        }}
    }} finally {{
        btn.disabled = false;
        btn.classList.remove('loading');
    }}
}}

// Withdraw from vault (redeem all user shares)
async function withdrawFromVault() {{
    if (!window.currentAccount) {{
        alert('Please connect your wallet first');
        return;
    }}

    if (!window.CURRENT_STRATEGY) {{
        alert('No strategy found');
        return;
    }}

    const btn = document.getElementById('withdrawBtn');

    try {{
        btn.disabled = true;
        btn.classList.add('loading');

        const onBase = await ensureBaseNetwork();
        if (!onBase) return;

        const web3 = new window.Web3(window.ethereum);

        // Get user's share balance
        const strategy = new web3.eth.Contract(window.STRATEGY_ABI, window.CURRENT_STRATEGY);
        const shares = await strategy.methods.balanceOf(window.currentAccount).call();

        console.log('Strategy address:', window.CURRENT_STRATEGY);
        console.log('User address:', window.currentAccount);
        console.log('Shares balance:', shares);

        if (shares === '0') {{
            alert('No shares to redeem');
            return;
        }}

        console.log('Attempting to redeem', shares, 'shares');

        // Redeem all shares
        const tx = await strategy.methods.redeem(
            shares,
            window.currentAccount,
            window.currentAccount
        ).send({{ from: window.currentAccount }});

        console.log('Withdraw successful:', tx);
        alert('Withdraw successful!');
        window.location.reload();

    }} catch (err) {{
        console.error('Withdraw failed:', err);
        if (err.code !== 4001 && err.code !== 'ACTION_REJECTED') {{
            alert('Withdraw failed: ' + (err.message || err));
        }}
    }} finally {{
        btn.disabled = false;
        btn.classList.remove('loading');
    }}
}}

// Reinvest yield (call report on strategy)
async function reinvestYield() {{
    if (!window.currentAccount) {{
        alert('Please connect your wallet first');
        return;
    }}

    if (!window.CURRENT_STRATEGY) {{
        alert('No strategy found');
        return;
    }}

    const btn = document.getElementById('reinvestBtn');

    try {{
        btn.disabled = true;
        btn.classList.add('loading');

        const onBase = await ensureBaseNetwork();
        if (!onBase) return;

        const web3 = new window.Web3(window.ethereum);
        const strategy = new web3.eth.Contract(window.STRATEGY_ABI, window.CURRENT_STRATEGY);

        const tx = await strategy.methods.report().send({{ from: window.currentAccount }});

        console.log('Reinvest successful:', tx);
        alert('Yield reinvested successfully!');
        window.location.reload();

    }} catch (err) {{
        console.error('Reinvest failed:', err);
        if (err.code !== 4001 && err.code !== 'ACTION_REJECTED') {{
            alert('Reinvest failed: ' + (err.message || err));
        }}
    }} finally {{
        btn.disabled = false;
        btn.classList.remove('loading');
    }}
}}

// Sweep tokens (call rescue on yeeter)
async function sweepTokens() {{
    if (!window.currentAccount) {{
        alert('Please connect your wallet first');
        return;
    }}

    if (!window.CURRENT_STRATEGY) {{
        alert('No strategy found');
        return;
    }}

    const btn = document.getElementById('sweepBtn');

    try {{
        btn.disabled = true;
        btn.classList.add('loading');

        const onBase = await ensureBaseNetwork();
        if (!onBase) return;

        const web3 = new window.Web3(window.ethereum);

        // Get YEETER address from strategy
        const strategy = new web3.eth.Contract(window.STRATEGY_ABI, window.CURRENT_STRATEGY);
        const yeeterAddress = await strategy.methods.YEETER().call();

        // Get want token address from yeeter
        const yeeter = new web3.eth.Contract(window.YEETER_ABI, yeeterAddress);
        const wantAddress = await yeeter.methods.want().call();

        // Call rescue with the want token
        const tx = await yeeter.methods.rescue(wantAddress).send({{ from: window.currentAccount }});

        console.log('Sweep successful:', tx);
        alert('Tokens swept successfully!');
        window.location.reload();

    }} catch (err) {{
        console.error('Sweep failed:', err);
        if (err.code !== 4001 && err.code !== 'ACTION_REJECTED') {{
            alert('Sweep failed: ' + (err.message || err));
        }}
    }} finally {{
        btn.disabled = false;
        btn.classList.remove('loading');
    }}
}}
    """)


def wallet_status_box():
    return Div(
        Span("Connect your wallet to get started", cls="wallet-status-text"),
        Button("Connect Wallet", cls="connect-btn", onclick="connectWallet()"),
        cls="wallet-box",
        id="walletStatusBox"
    )


def header():
    return Div(
        Img(src="/static/yfi_logo.png", alt="Yearn", cls="header-icon"),
        H1("Cowboy Vaults"),
        cls="header"
    )


def subtitle():
    return P(
        "Deploy a ",
        Strong("Yearn"),
        " vault that automatically ",
        Strong("reinvests yield"),
        " into True Markets.",
        cls="subtitle"
    )


def deploy_vault_card():
    market_options = [Option("Select a True Market to invest", value="", disabled=True, selected=True)]
    for market in MARKETS:
        market_options.append(Option(market["description"], value=market["id"]))

    return Div(
        H2("Deploy New Vault", cls="card-title"),
        Select(
            *market_options,
            cls="search-input",
            id="marketSelect"
        ),
        Button("Deploy Vault", cls="btn btn-primary", style="margin-top: 16px;", id="deployVaultBtn", onclick="deployVault()"),
        cls="card"
    )


def my_vaults_card():
    return Div(
        H2("My Vaults", cls="card-title"),
        Div(
            P("Loading...", cls="empty-state"),
            cls="vault-list",
            id="vaultsList"
        ),
        cls="card"
    )


def vault_info_card(vault_address: str):
    return Div(
        H2("Info", cls="card-title"),
        Div(
            P(Strong("Market: "), Span("Loading...", id="vaultMarket"), cls="vault-meta-item"),
            P(Strong("Strategy: "), Code(vault_address), cls="vault-meta-item"),
            cls="vault-meta"
        ),
        Div(
            Div(
                Span("Wallet Balance", cls="vault-stat-label"),
                Span("--", cls="vault-stat-value", id="walletBalance"),
                cls="vault-stat"
            ),
            Div(
                Span("Amount Deposited", cls="vault-stat-label"),
                Span("--", cls="vault-stat-value", id="amountDeposited"),
                cls="vault-stat"
            ),
            Div(
                Span("Claimable Yield", cls="vault-stat-label"),
                Span("--", cls="vault-stat-value", id="claimableYield"),
                cls="vault-stat"
            ),
            Div(
                Span("True Markets Tokens", cls="vault-stat-label"),
                Span("--", cls="vault-stat-value", id="trueMarketsTokens"),
                cls="vault-stat"
            ),
            cls="vault-stats"
        ),
        cls="card"
    )


def ride_card():
    return Div(
        H2("Ride", cls="card-title"),
        Div(
            Button("Deposit", cls="btn btn-primary action-btn", id="depositBtn", onclick="depositToVault()"),
            P(
                "Deposits your entire USDC balance into the vault",
                cls="action-description"
            ),
            cls="action-row"
        ),
        Div(
            Button("Withdraw", cls="btn btn-outline action-btn", id="withdrawBtn", onclick="withdrawFromVault()"),
            P(
                "Withdraws all USDC from the vault",
                cls="action-description"
            ),
            cls="action-row"
        ),
        cls="card"
    )


def manage_card():
    return Div(
        H2("Manage", cls="card-title"),
        Div(
            Button("Reinvest", cls="btn btn-primary action-btn", id="reinvestBtn", onclick="reinvestYield()"),
            P(
                "Reinvests claimable yield into the True Market",
                cls="action-description"
            ),
            cls="action-row"
        ),
        Div(
            Button("Sweep", cls="btn btn-outline action-btn", id="sweepBtn", onclick="sweepTokens()"),
            P(
                "Sweeps True Market tokens from the Yeeter into your wallet",
                cls="action-description"
            ),
            cls="action-row"
        ),
        cls="card"
    )


app, rt = fast_app(
    pico=False,
    hdrs=[
        Script(src="https://unpkg.com/web3modal@1.9.12/dist/index.js"),
        Script(src="https://unpkg.com/web3@1.10.0/dist/web3.min.js"),
        Style(STYLES),
    ]
)


@rt("/")
def get():
    return Div(
        header(),
        subtitle(),
        wallet_status_box(),
        deploy_vault_card(),
        my_vaults_card(),
        get_wallet_script(),
        cls="container"
    )


@rt("/vault/{address}")
def get(address: str):
    return Div(
        header(),
        subtitle(),
        wallet_status_box(),
        vault_info_card(address),
        ride_card(),
        manage_card(),
        A("← Back to Vaults", href="/", cls="back-link"),
        get_wallet_script(strategy_address=address),
        cls="container"
    )


if __name__ == "__main__":
    serve()
