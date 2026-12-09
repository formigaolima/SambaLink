# SambaLink Token (SBL) — prototype

Status: source code scaffold only. Not deployed, audited, offered, or transferable on a live network.

## Design
- ERC-20, OpenZeppelin Contracts
- Name: SambaLink Token
- Symbol: SBL
- Fixed supply: 1,000,000,000 SBL (18 decimals)
- 0% transfer tax
- No owner/admin, additional minting, pause, blacklist, or upgrade functions
- Constructor mints the entire supply to the deploying wallet.

## Important allocation warning
The current contract mints all tokens to the deployer. This is a test scaffold, NOT the final distribution design. Before any mainnet deployment, decide and verify allocation wallets and implement a reviewed distribution mechanism (or distribute using a documented multisig process). Never share a seed phrase or private key.

## Free test workflow
1. Install Node.js and dependencies: `npm install`
2. Copy `.env.example` to `.env` and set a dedicated TEST wallet private key.
3. Obtain test MATIC from an official Polygon Amoy faucet; test tokens have no monetary value.
4. Run `npm test`, then `npm run compile`.
5. Only after tests, run `npm run deploy:amoy`.

The deployer key belongs only in the local ignored `.env` file. Never paste it into ChatGPT, GitHub, source code, screenshots, or a public repository.

## Polygon Amoy
Chain ID: 80002. Testnet deployment requires test MATIC for gas; do not buy mainnet MATIC for this development phase.

## Before Polygon mainnet
- Complete automated unit, integration, and invariant tests.
- Independent smart-contract security review/audit.
- Confirm allocation addresses and custody/multisig policy.
- Review EU MiCA, consumer, AML, tax, and marketing obligations with qualified counsel.
- Obtain explicit project-owner approval and confirm any unavoidable deployment fee.
- Verify deployed bytecode and publish verified source on the block explorer.

No sale, liquidity pool, price, return, or investment promise is part of this prototype.
