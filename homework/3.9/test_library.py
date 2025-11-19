import pytest

import library


def setup_function(fn):
    # 确保每个测试都有干净的状态
    library.reset_state()


def test_borrow_success_decrements_inventory():
    library.register_user('alice')
    library.add_book('The Hobbit', 2)

    assert library.borrow_book('alice', 'The Hobbit') is True
    assert library.INVENTORY['The Hobbit'] == 1


def test_borrow_until_out_of_stock_then_error():
    library.register_user('bob')
    library.add_book('1984', 1)

    # 第一次借阅成功
    assert library.borrow_book('bob', '1984') is True
    assert library.INVENTORY['1984'] == 0

    # 第二次借阅应该抛出 OutOfStockError
    with pytest.raises(library.OutOfStockError):
        library.borrow_book('bob', '1984')


def test_borrow_user_not_found_raises():
    library.add_book('Dune', 1)
    with pytest.raises(library.UserNotFoundError):
        library.borrow_book('charlie', 'Dune')


def test_borrow_book_not_found_raises():
    library.register_user('diana')
    with pytest.raises(library.BookNotFoundError):
        library.borrow_book('diana', 'Nonexistent Book')


def test_borrow_invalid_input_types_raise_typeerror():
    library.register_user('eve')
    library.add_book('Sapiens', 1)
    with pytest.raises(TypeError):
        library.borrow_book(123, 'Sapiens')
    with pytest.raises(TypeError):
        library.borrow_book('eve', None)

# ==========================================================
# 以下是新添加的测试用例，用于覆盖“missing”的代码
# ==========================================================

def test_return_book_increments_inventory_and_records():
    """测试还书功能：增加库存并添加记录"""
    library.register_user('frank')
    library.add_book('The Stand', 1)

    # 先借走，库存变为 0
    library.borrow_book('frank', 'The Stand')
    assert library.INVENTORY['The Stand'] == 0

    # 现在归还，库存应变为 1
    assert library.return_book('frank', 'The Stand') is True
    assert library.INVENTORY['The Stand'] == 1

    # 检查记录
    records = library.get_borrow_records()
    assert records == [
        ('borrow', 'frank', 'The Stand'),
        ('return', 'frank', 'The Stand')
    ]

def test_return_book_not_in_inventory_adds_it():
    """测试归还一本不在库存中的书：应将其添加到库存"""
    library.register_user('grace')
    
    # 归还一本库存中没有的书
    assert library.return_book('grace', 'New Book') is True
    
    # 该书现在应该在库存中，数量为 1
    assert library.INVENTORY['New Book'] == 1

def test_return_book_invalid_types_raise():
    """测试 return_book 的类型检查"""
    with pytest.raises(TypeError):
        library.return_book(123, 'A Book') # user 不是 str
    with pytest.raises(TypeError):
        library.return_book('grace', False) # book 不是 str

def test_get_borrow_records_returns_correct_history():
    """测试获取借阅记录的功能"""
    library.register_user('heidi')
    library.add_book('Foundation', 2)

    assert library.get_borrow_records() == []  # 初始应为空

    library.borrow_book('heidi', 'Foundation')
    library.return_book('heidi', 'Foundation')
    library.borrow_book('heidi', 'Foundation')

    expected_records = [
        ('borrow', 'heidi', 'Foundation'),
        ('return', 'heidi', 'Foundation'),
        ('borrow', 'heidi', 'Foundation')
    ]
    assert library.get_borrow_records() == expected_records

def test_register_user_invalid_type_raises():
    """测试 register_user 的类型检查（红色代码行）"""
    with pytest.raises(TypeError, match="user must be a str"):
        library.register_user(12345)

def test_add_book_invalid_types_raise():
    """测试 add_book 的类型和值检查（红色代码行）"""
    # 测试 book 不是 str
    with pytest.raises(TypeError, match="book must be a str"):
        library.add_book(None, 1)
        
    # 测试 count 是负数
    with pytest.raises(ValueError, match="count must be a non-negative int"):
        library.add_book('War and Peace', -5)

    # 测试 count 不是 int
    with pytest.raises(ValueError, match="count must be a non-negative int"):
        library.add_book('War and Peace', 1.5)