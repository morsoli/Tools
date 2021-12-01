from web3 import Web3



def test():
    w3 = Web3(Web3.EthereumTesterProvider())
    if w3.isConnected():
        print("connect success!!!")
        for account in w3.eth.accounts:
            print("{}:".format((account)))
            balance = w3.eth.get_balance(account)
            print(Web3.fromWei(balance, "ether"))

def test2():
    w3 = Web3(Web3.EthereumTesterProvider())
    latest = w3.eth.get_block('latest')
    print(latest)
    
def test3():
    w3 = Web3(Web3.EthereumTesterProvider())
    acc1 = w3.eth.account.create()
    print("acc1 is: {}".format(acc1.address))
    acc2 = w3.eth.account.create()
    print("acc2 is: {}".format(acc2.address))
    
def compile_sol():
    import os
    import json
    from web3 import Web3
    
    # 编译 solidity
    # https://github.com/iamdefinitelyahuman/py-solc-x
    from solcx import compile_standard, install_solc
    
    with open('./Storage.sol', 'r', encoding='utf-8') as f:
        storage_file = f.read()
    
    # 下载0.6.0版本的Solidity编译器
    #install_solc('0.6.0')
    
    # 编译Solidity
    compiled_sol = compile_standard(
        {
            "language": "Solidity",
            # Solidity文件
            "sources": {"Storage.sol": {"content": storage_file}},
            "settings": {
                "outputSelection": {
                    "*": {
                        # 编译后产生的内容
                        "*": ["abi", "metadata", "evm.bytecode", "evm.bytecode.sourceMap"]
                    }
                }
            },
        },
        # 版本，与编写智能合约时Solidity使用的版本对应
        solc_version="0.6.0",
    )
    
    # 编译后的结果写入文件
    with open('compiled_code.json', 'w') as f:
        json.dump(compiled_sol, f)
    
if __name__ == "__main__":
    compile_sol()