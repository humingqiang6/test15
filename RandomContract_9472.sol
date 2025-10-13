// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

contract RandomContract_9472 {
    address payable public owner;

    constructor() {
        owner = payable(msg.sender);
    }

    function withdraw() external {
        require(msg.sender == owner, "Only the owner can withdraw");
        owner.transfer(address(this).balance);
    }

    // A payable function that sends funds to the contract
    function fundContract() external payable {
        // The contract now holds the sent Ether
    }

    // Function to check the contract's balance
    function getBalance() external view returns (uint256) {
        return address(this).balance;
    }
}