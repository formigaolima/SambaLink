# SambaLink Token (SBL) — draft only

This folder contains an un-deployed ERC-20 compatible fixed-supply contract draft. ERC-20 compatibility is also commonly used on BNB Smart Chain (BEP-20-compatible tooling).

## Draft parameters
- Name: SambaLink
- Symbol: SBL
- Initial supply: 1,000,000,000 SBL
- Decimals: 18 (OpenZeppelin ERC20 default)
- Additional minting: none in this contract
- Transfer tax: none in this contract
- Initial recipient: the deploying wallet receives the full initial supply

## Important allocation mismatch
A proposed allocation discussed separately (community, liquidity, cultural projects, treasury, team vesting, partnerships) is not implemented by this simple contract. Before deployment, decide whether to use separate vesting/treasury contracts and publish exact wallet allocations. Do not promise locked liquidity or vesting unless contracts and evidence exist.

## Before any deployment or public offer
1. Obtain legal advice on EU MiCA and any applicable financial, consumer, AML, sanctions, tax, and marketing rules.
2. Define token utility, governance, transfer restrictions (if any), distribution, treasury controls, and risk disclosures.
3. Have the contract independently reviewed and audited; add tests and deployment verification.
4. Use a hardware wallet or multisig for treasury and deployment administration.
5. Publish verified contract address and source only after deployment and independent verification.

This code is educational development material, not an offer, investment recommendation, or guarantee of value. It has not been audited and must not be deployed with funds or promoted as a live token.
