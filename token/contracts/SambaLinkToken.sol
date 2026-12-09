// SPDX-License-Identifier: MIT
pragma solidity ^0.8.24;

import {ERC20} from "@openzeppelin/contracts/token/ERC20/ERC20.sol";

/**
 * @title SambaLinkToken
 * @notice Fixed-supply ERC-20 prototype for the SambaLink project.
 * @dev No owner, mint, pause, blacklist, tax, or upgrade functions.
 *      The complete fixed supply is minted to the deployer at construction.
 *      Do not deploy to mainnet until allocation wallets, legal review,
 *      independent security review, and operational controls are approved.
 */
contract SambaLinkToken is ERC20 {
    uint256 public constant MAX_SUPPLY = 1_000_000_000 ether;

    constructor() ERC20("SambaLink Token", "SBL") {
        _mint(msg.sender, MAX_SUPPLY);
    }
}
