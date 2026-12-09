# SBL allocation and custody — decision draft

Status: proposed policy only. No allocations or transfers have been executed.

## Proposed allocation (1,000,000,000 SBL)
| Bucket | Share | Amount |
|---|---:|---:|
| Community and education | 35% | 350,000,000 |
| Liquidity reserve | 25% | 250,000,000 |
| Cultural projects | 15% | 150,000,000 |
| Treasury | 10% | 100,000,000 |
| Team (vesting to be designed) | 10% | 100,000,000 |
| Partnerships | 5% | 50,000,000 |

## Critical contract design choice
The current prototype mints the full supply to the deployer. This does not enforce the table above. Before mainnet, choose one of these approaches:
1. Constructor mints directly to six independently verified destination wallets; simplest, but no on-chain vesting enforcement.
2. Constructor allocates to audited vesting/treasury/distributor contracts; stronger policy enforcement but more code, testing, and review.
3. Deploy fixed supply to a project-controlled multisig, then distribute under a published and independently reviewed policy.

Do not choose destination addresses until the project owner verifies control, custody, and purpose of each wallet. Never put private keys or seed phrases in GitHub.

## Governance and permissions
The current token contract deliberately has no privileged owner and no functions to mint, pause, blacklist, change fees, or upgrade. This is simple and limits administrator abuse. It also means mistakes in the initial allocation cannot be corrected by an administrator. Verify the constructor recipient and deployment transaction before accepting a deployment.

## Decisions still required
- Whether the proposed percentages are final.
- Exact wallet addresses and signers for each bucket.
- Vesting schedule and cliff for the team allocation.
- Custody and spending approval rules for treasury.
- Whether liquidity allocation should exist at all before a compliant public launch.
- Legal classification and required disclosures in each intended market.

No token sale, yield, price, exchange listing, or liquidity is promised or implemented.
