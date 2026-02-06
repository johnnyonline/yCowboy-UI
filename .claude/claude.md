# Flex UI - Claude Context

## Project Overview
A DeFi web application for managing lending positions and collateralized borrowing (troves) using the Flex protocol on Ethereum.

## Tech Stack
- **Framework**: FastHTML (Python-based web framework)
- **Blockchain**: Web3.py for Ethereum smart contract interaction
- **Deployment**: Vercel with Python serverless functions
- **Package Manager**: `uv` (not pip)
- **Styling**: Custom CSS

## Development Philosophy
- **Simplicity**: Write simple, straightforward code
- **Readability**: Make code easy to understand
- **Performance**: Consider performance without sacrificing readability
- **Maintainability**: Write code that's easy to update
- **Reusability**: Create reusable components and functions
- **Less Code = Less Debt**: Minimize code footprint

## Code Style & Conventions

### Python
- Use type hints for all function parameters and returns
- Keep functions focused and single-purpose
- **DRY is critical** - always reuse existing helpers and components
- No emojis in code or commits unless explicitly requested

### Token Symbol Handling
- **Display**: Use proper case (`tBTC`, `crvUSD`)
- **File paths**: ALWAYS lowercase (`tbtc.png`, `crvusd.png`)
- **Pattern**: `Img(src=f"/static/{symbol.lower()}.png")`
- **Reason**: File systems are case-sensitive on deployment

### Number Formatting
- **Storage**: Always store blockchain values in their native precision (use `token.decimals()` to determine)
- **Precision**: Store allowances/balances as strings in full precision to avoid floating point issues
- **Comparison**: Compare values as BigInt in JavaScript: `BigInt(allowanceWei) > BigInt(amountWei)`
- **Display**: Only format for display at render time (floor values, don't round up)

## Key Patterns

### Data Fetching
- Use `data.py` which batches all RPC calls into a single multicall
- Returns both public data and user-specific data (if address provided)

### Button Validation (Approve + Action Pattern)
```javascript
validateApproveAndActionButtons('approveBtnId', 'actionBtnId', {
    amount: amount,
    walletBalance: window.userAssetBalanceFull || 0,
    allowanceWei: window.userAssetAllowanceWei || '0',  // Wei as string!
    otherChecks: () => amount > 0 && amount <= maxAmount
});
```

### Triggering Validation After Updates
```javascript
// After approval or data refresh
triggerValidation('input_field_name');  // Dispatches input event
```

### Component Reuse
Always use existing components from `components.py`:
- `default_panel()` - Standard panel with metrics
- `token_input_content()` - Token input with icon
- `action_button()` - Styled action buttons
- `header_bar()`, `back_header_bar()` - Navigation bars
- `warning_panel()` - Red warning box

### Static File References
```python
# WRONG: Img(src=f"/static/{symbol}.png")
# RIGHT: Img(src=f"/static/{symbol.lower()}.png")
```

## Important Gotchas

1. **Case Sensitivity**: Static file paths are case-sensitive on Vercel
2. **Floating Point**: Always use Wei strings for precision-critical comparisons
3. **Button States**: Must call `triggerValidation()` after data updates
4. **DRY**: Never duplicate code - check `scripts.py` and `components.py` first
5. **Package Manager**: Use `uv`, not `pip`

## Notes for Claude
- Always check existing helpers before creating new ones
- Follow established patterns - look at similar existing code
- Keep the codebase clean and DRY
- Consider Vercel deployment constraints (serverless, case-sensitive filesystem)
