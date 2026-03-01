"""
测试 Yahoo Finance 数据获取功能
测试 get_YFin_data_online 函数
"""

import sys
import os
from datetime import datetime, timedelta

# 添加项目根目录到 Python 路径
project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, project_root)

from tradingagents.dataflows.y_finance import get_YFin_data_online, get_balance_sheet, get_cashflow, get_income_statement, get_insider_transactions
import os
proxy = 'http://127.0.0.1:33210'
os.environ['HTTP_PROXY'] = proxy
os.environ['HTTPS_PROXY'] = proxy

def test_basic_stock_data(symbol):
    """测试基本股票数据获取"""
    print("\n" + "=" * 60)
    print(f"测试 1: 获取 {symbol} 股票最近一周的数据")
    print("=" * 60)
    
    # 计算日期范围（最近一周）
    end_date = datetime.now()
    start_date = end_date - timedelta(days=7)
    
    start_date_str = start_date.strftime("%Y-%m-%d")
    end_date_str = end_date.strftime("%Y-%m-%d")
    
    print(f"股票代码: {symbol}")
    print(f"开始日期: {start_date_str}")
    print(f"结束日期: {end_date_str}")
    print("-" * 60)
    
    try:
        result = get_YFin_data_online(symbol, start_date_str, end_date_str)
        print("数据获取成功！")
        print("\n数据预览:")
        # 只显示前 500 个字符
        if len(result) > 500:
            print(result[:500] + "\n... (数据太长，只显示前 500 字符)")
        else:
            print(result)
        return True
    except Exception as e:
        print(f"❌ 测试失败: {e}")
        return False


def test_balance_sheet(symbol="AAPL", freq="quarterly"):
    """测试资产负债表数据获取"""
    print("\n" + "=" * 60)
    print(f"测试: 获取 {symbol} 的{freq}资产负债表数据")
    print("=" * 60)
    
    print(f"股票代码: {symbol}")
    print(f"频率: {freq}")
    print("-" * 60)
    
    try:
        result = get_balance_sheet(symbol, freq)
        print("资产负债表数据获取成功！")
        print("\n数据预览:")
        # 只显示前 500 个字符
        if len(result) > 500:
            print(result[:500] + "\n... (数据太长，只显示前 500 字符)")
        else:
            print(result)
        return True
    except Exception as e:
        print(f"❌ 测试失败: {e}")
        return False


def test_cashflow(symbol="AAPL", freq="quarterly"):
    """测试现金流量表数据获取"""
    print("\n" + "=" * 60)
    print(f"测试: 获取 {symbol} 的{freq}现金流量表数据")
    print("=" * 60)
    
    print(f"股票代码: {symbol}")
    print(f"频率: {freq}")
    print("-" * 60)
    
    try:
        result = get_cashflow(symbol, freq)
        print("现金流量表数据获取成功！")
        print("\n数据预览:")
        # 只显示前 500 个字符
        if len(result) > 500:
            print(result[:500] + "\n... (数据太长，只显示前 500 字符)")
        else:
            print(result)
        return True
    except Exception as e:
        print(f"❌ 测试失败: {e}")
        return False


def test_income_statement(symbol="AAPL", freq="quarterly"):
    """测试利润表数据获取"""
    print("\n" + "=" * 60)
    print(f"测试: 获取 {symbol} 的{freq}利润表数据")
    print("=" * 60)
    
    print(f"股票代码: {symbol}")
    print(f"频率: {freq}")
    print("-" * 60)
    
    try:
        result = get_income_statement(symbol, freq)
        print("利润表数据获取成功！")
        print("\n数据预览:")
        # 只显示前 500 个字符
        if len(result) > 500:
            print(result[:500] + "\n... (数据太长，只显示前 500 字符)")
        else:
            print(result)
        return True
    except Exception as e:
        print(f"❌ 测试失败: {e}")
        return False


def test_insider_transactions(symbol="AAPL"):
    """测试内部人交易数据获取"""
    print("\n" + "=" * 60)
    print(f"测试: 获取 {symbol} 的内部人交易数据")
    print("=" * 60)
    
    print(f"股票代码: {symbol}")
    print("-" * 60)
    
    try:
        result = get_insider_transactions(symbol)
        print("内部人交易数据获取成功！")
        print("\n数据预览:")
        # 只显示前 500 个字符
        if len(result) > 500:
            print(result[:500] + "\n... (数据太长，只显示前 500 字符)")
        else:
            print(result)
        return True
    except Exception as e:
        print(f"❌ 测试失败: {e}")
        return False


def test_multiple_symbols():
    """测试多个股票代码"""
    print("\n" + "=" * 60)
    print("测试 2: 测试多个股票代码")
    print("=" * 60)
    
    symbols = ["AAPL", "MSFT", "GOOGL"]
    end_date = datetime.now()
    start_date = end_date - timedelta(days=5)
    
    start_date_str = start_date.strftime("%Y-%m-%d")
    end_date_str = end_date.strftime("%Y-%m-%d")
    
    success_count = 0
    
    for symbol in symbols:
        print(f"\n测试股票: {symbol}")
        print(f"日期范围: {start_date_str} 至 {end_date_str}")
        print("-" * 60)
        
        try:
            result = get_YFin_data_online(symbol, start_date_str, end_date_str)
            
            if "No data found" in result:
                print(f"⚠️  {symbol}: 未找到数据")
            else:
                print(f"✓ {symbol}: 数据获取成功")
                # 统计数据行数
                lines = result.split("\n")
                data_lines = [l for l in lines if l and not l.startswith("#")]
                print(f"  数据行数: {len(data_lines) - 1}")  # 减去表头
                success_count += 1
        except Exception as e:
            print(f"❌ {symbol}: 测试失败 - {e}")
    
    print(f"\n总结: {success_count}/{len(symbols)} 个股票数据获取成功")
    return success_count == len(symbols)


def test_date_formats():
    """测试日期格式验证"""
    print("\n" + "=" * 60)
    print("测试 3: 测试日期格式验证")
    print("=" * 60)
    
    # 测试正确的日期格式
    print("\n3.1 测试正确的日期格式")
    print("-" * 60)
    try:
        result = get_YFin_data_online("AAPL", "2024-01-01", "2024-01-05")
        print("✓ 正确的日期格式测试通过")
        success_1 = True
    except Exception as e:
        print(f"❌ 正确的日期格式测试失败: {e}")
        success_1 = False
    
    # 测试错误的日期格式
    print("\n3.2 测试错误的日期格式（应该抛出异常）")
    print("-" * 60)
    try:
        result = get_YFin_data_online("AAPL", "01-01-2024", "05-01-2024")
        print("❌ 错误的日期格式应该抛出异常但没有")
        success_2 = False
    except ValueError as e:
        print(f"✓ 正确捕获日期格式错误: {e}")
        success_2 = True
    except Exception as e:
        print(f"⚠️  捕获到其他异常: {e}")
        success_2 = True
    
    return success_1 and success_2


def test_invalid_symbol():
    """测试无效的股票代码"""
    print("\n" + "=" * 60)
    print("测试 4: 测试无效的股票代码")
    print("=" * 60)
    
    invalid_symbol = "INVALID_SYMBOL_XYZ"
    end_date = datetime.now()
    start_date = end_date - timedelta(days=7)
    
    start_date_str = start_date.strftime("%Y-%m-%d")
    end_date_str = end_date.strftime("%Y-%m-%d")
    
    print(f"股票代码: {invalid_symbol}")
    print(f"日期范围: {start_date_str} 至 {end_date_str}")
    print("-" * 60)
    
    try:
        result = get_YFin_data_online(invalid_symbol, start_date_str, end_date_str)
        
        if "No data found" in result:
            print(f"✓ 正确处理无效股票代码")
            print(f"返回信息: {result}")
            return True
        else:
            print(f"⚠️  无效股票代码返回了数据（可能是真实股票）")
            return True
    except Exception as e:
        print(f"❌ 测试失败: {e}")
        return False


def test_date_range_edge_cases():
    """测试日期范围边界情况"""
    print("\n" + "=" * 60)
    print("测试 5: 测试日期范围边界情况")
    print("=" * 60)
    
    # 测试单日数据
    print("\n5.1 测试单日数据")
    print("-" * 60)
    date_str = "2024-01-15"
    try:
        result = get_YFin_data_online("AAPL", date_str, date_str)
        if "No data found" in result:
            print("⚠️  单日没有数据（可能是非交易日）")
            success_1 = True
        else:
            print("✓ 单日数据获取成功")
            success_1 = True
    except Exception as e:
        print(f"❌ 单日数据测试失败: {e}")
        success_1 = False
    
    # 测试较长时间范围
    print("\n5.2 测试较长时间范围（一个月）")
    print("-" * 60)
    end_date = datetime(2024, 1, 31)
    start_date = datetime(2024, 1, 1)
    
    try:
        result = get_YFin_data_online(
            "AAPL",
            start_date.strftime("%Y-%m-%d"),
            end_date.strftime("%Y-%m-%d")
        )
        
        if "No data found" not in result:
            lines = result.split("\n")
            data_lines = [l for l in lines if l and not l.startswith("#") and "Date" not in l]
            print(f"✓ 一个月数据获取成功，共 {len(data_lines)} 条记录")
            success_2 = True
        else:
            print("⚠️  一个月数据未找到")
            success_2 = False
    except Exception as e:
        print(f"❌ 长时间范围测试失败: {e}")
        success_2 = False
    
    return success_1 and success_2


def run_all_tests():
    """运行所有测试"""
    print("\n" + "🧪" * 30)
    print("开始运行 Yahoo Finance 数据获取测试套件")
    print("🧪" * 30)
    
    tests = [
        ("基本股票数据获取", test_basic_stock_data),
        ("多个股票代码", test_multiple_symbols),
        ("日期格式验证", test_date_formats),
        ("无效股票代码", test_invalid_symbol),
        ("日期范围边界情况", test_date_range_edge_cases),
    ]
    
    results = []
    
    for test_name, test_func in tests:
        try:
            result = test_func()
            results.append((test_name, result))
        except Exception as e:
            print(f"\n❌ 测试 '{test_name}' 执行时出现异常: {e}")
            results.append((test_name, False))
    
    # 打印测试总结
    print("\n" + "=" * 60)
    print("测试结果总结")
    print("=" * 60)
    
    passed = sum(1 for _, result in results if result)
    total = len(results)
    
    for test_name, result in results:
        status = "✓ 通过" if result else "❌ 失败"
        print(f"{status}: {test_name}")
    
    print("-" * 60)
    print(f"总计: {passed}/{total} 个测试通过")
    print(f"通过率: {passed/total*100:.1f}%")
    print("=" * 60)
    
    return passed == total


if __name__ == "__main__":
    print("\n📊 Yahoo Finance 数据获取功能测试脚本")
    print("=" * 60)
    print("此脚本测试 tradingagents.dataflows.y_finance 模块中的")
    print("get_YFin_data_online, get_balance_sheet, get_cashflow,")
    print("get_income_statement, 和 get_insider_transactions 函数")
    print("=" * 60)
    
    # 运行特定测试
    # print("\n运行基本股票数据测试...")
    # test_basic_stock_data('CRCL')
    
    print("\n运行资产负债表测试...")
    test_balance_sheet('CRCL', 'quarterly')
    
    print("\n运行现金流量表测试...")
    test_cashflow('CRCL', 'quarterly')

    print("\n运行利润表测试...")
    test_income_statement('CRCL', 'quarterly')

    print("\n运行内部人交易测试...")
    test_insider_transactions('CRCL')
    
    # 如果你想运行所有测试，取消下面的注释
    # all_passed = run_all_tests()
    #
    # if all_passed:
    #     print("\n🎉 所有测试通过！")
    #     sys.exit(0)
    # else:
    #     print("\n⚠️  部分测试失败，请检查上述输出")
    #     sys.exit(1)
