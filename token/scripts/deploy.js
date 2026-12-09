const hre = require("hardhat");

async function main() {
  if (hre.network.name !== "polygonAmoy") {
    throw new Error("This prototype deploy script is restricted to Polygon Amoy.");
  }
  const [deployer] = await hre.ethers.getSigners();
  if (!deployer) throw new Error("Set DEPLOYER_PRIVATE_KEY in a local .env file.");
  console.log("Deploying from:", deployer.address);

  const Token = await hre.ethers.getContractFactory("SambaLinkToken");
  const token = await Token.deploy();
  await token.waitForDeployment();

  console.log("SambaLinkToken:", await token.getAddress());
  console.log("Network:", hre.network.name, "(chain ID 80002)");
  console.log("Total supply:", (await token.totalSupply()).toString());
  console.log("IMPORTANT: testnet deployment only; this is not a public token launch.");
}

main().catch((error) => {
  console.error(error);
  process.exitCode = 1;
});
