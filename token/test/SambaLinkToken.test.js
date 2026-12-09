const { expect } = require("chai");
const { ethers } = require("hardhat");

describe("SambaLinkToken", function () {
  it("mints the fixed supply to the deployer", async function () {
    const [deployer] = await ethers.getSigners();
    const Token = await ethers.getContractFactory("SambaLinkToken");
    const token = await Token.deploy();
    await token.waitForDeployment();

    expect(await token.name()).to.equal("SambaLink Token");
    expect(await token.symbol()).to.equal("SBL");
    expect(await token.totalSupply()).to.equal(ethers.parseEther("1000000000"));
    expect(await token.balanceOf(deployer.address)).to.equal(ethers.parseEther("1000000000"));
  });

  it("allows normal transfers without a transfer tax", async function () {
    const [deployer, recipient] = await ethers.getSigners();
    const Token = await ethers.getContractFactory("SambaLinkToken");
    const token = await Token.deploy();
    await token.waitForDeployment();

    await token.transfer(recipient.address, ethers.parseEther("100"));
    expect(await token.balanceOf(recipient.address)).to.equal(ethers.parseEther("100"));
    expect(await token.balanceOf(deployer.address)).to.equal(ethers.parseEther("999999900"));
  });

  it("does not expose owner or mint administration", async function () {
    const Token = await ethers.getContractFactory("SambaLinkToken");
    const token = await Token.deploy();
    await token.waitForDeployment();

    expect(token.owner).to.equal(undefined);
    expect(token.mint).to.equal(undefined);
  });
});
