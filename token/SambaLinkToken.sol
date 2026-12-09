// SPDX-License-Identifier: MIT
pragma solidity ^0.8.24;

import "@openzeppelin/contracts/token/ERC20/ERC20.sol";

/// @title SambaLink Token (SBL) — draft only
/// @notice Fixed-supply ERC-20 compatible token. Not audited or deployed.
/// @dev Intended for BNB Smart Chain compatibility after legal and security review.
contract SambaLinkToken is ERC20 {
    uint256 public constant INITIAL_SUPPLY = 1_000_000_000 * 10 ** 18;

    constructor() ERC20("SambaLink", "SBL") {
        _mint(msg.sender, INITIAL_SUPPLY);
    }
}
