import ast
import math
import operator


#các tính năng có trong máy tính
BINARY_OPERATORS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.FloorDiv: operator.floordiv,
    ast.Mod: operator.mod,
    ast.Pow: operator.pow,
}
UNARY_OPERATORS = {
    ast.USub: operator.neg,
    ast.UAdd: operator.pos,
}
FUNCTIONS = {
    "sqrt": math.sqrt,
    "sin": lambda x: math.sin(math.radians(x)),
    "cos": lambda x: math.cos(math.radians(x)),
    "tan": lambda x: math.tan(math.radians(x)),
    "log": math.log10,
}
class CalculatorError(Exception):
    """Lỗi khi vi phạm quy tắc toán học(chia cho 0, cú pháp sai,...."""
    pass
def _eval(node):# đệ quy đánh giá nút
    """"Phần này sẽ tính 1 nút của cây biểu thức, lấy từ các danh sách phép toán"""
    #Kiểu nút, kiểu giá trị
    if isinstance(node, ast.Expression):
        return _eval(node.body) #coi nút đầu tiên là nút mẹ(biểu thức)
    if isinstance(node, ast.Constant):
        if isinstance(node.value, (int, float)) and not isinstance(node.value, bool):#kiểm tra dạng số thực/nguyên mà không phải Boolean
            return node.value
        raise CalculatorError("Biểu thức không hợp lệ")
    #Phép 2 ngoi
    if isinstance(node, ast.BinOp) and type(node.op) in BINARY_OPERATORS:
        left = _eval(node.left) # tính vế trái-> lưu biến
        right = _eval(node.right) # tính vế phải-> lưu biến
        if isinstance(node.op, ast.Div) and right == 0:#lỗi chia 0
            raise CalculatorError("Không thể chia cho 0")
        if isinstance(node.op, ast.Pow) and abs(right)>1000:#lỗi dữ lieu khi số mũ quá lớn
            raise CalculatorError("Số mũ nhập vào quá lớn")
        return BINARY_OPERATORS[type(node.op)](left, right)

    if isinstance(node, ast.UnaryOp) and type(node.op) in UNARY_OPERATORS:
        return UNARY_OPERATORS[type(node.op)](_eval(node.operand))

    if (
        isinstance(node, ast.Call)
        and isinstance(node.func, ast.Name)
        and node.func.id in FUNCTIONS
        and len(node.args) == 1
        and not node.keywords
    ):
        return FUNCTIONS[(node.func.id)](_eval(node.args[0]))
    raise CalculatorError("Biểu thức không hợp lệ! Vui lòng nhập lại.")
#Nhận biểu thức, trả kết quả
def tinhtoan(expression):
    exp=expression.strip()
    exp = exp.replace("x", "*").replace("×", "*").replace("^", "**").replace("÷", "/")
    if not exp:
        raise CalculatorError("Biểu thức trống!")
    exp= exp.replace("x","*").replace("^","**").replace("÷","/")
    try:
        tree=ast.parse(exp, mode="eval")
        result=_eval(tree)
    except CalculatorError:
        raise
    except SyntaxError:
        raise CalculatorError ("Biểu thức không hợp lệ! Vui lòng nhập lại.")
    except ValueError:
        raise CalculatorError ("Giá trị ngoài miền xác định!")
    except OverflowError:
        raise CalculatorError ("Kết quả quá lớn!")
    except ZeroDivisionError:
        raise CalculatorError ("Không thể chia cho 0!")

    if isinstance(result, complex):
        raise CalculatorError ("Giá trị ngoài miền xác định!")
    #chống bẫy giá trị IEEE 754
    if isinstance(result, float):
        result = round(result,10)
        if result.is_integer():
            result = int(result)
    return result
if __name__== "__main__":
    for bieu_thuc in ["2 + 3 * 4", "(2+3)*4", "-5+3", "2^10", "10/4", "0.1+0.2",
        "sin(30)", "cos(60)", "sqrt(16)", "log(1000)",
        "1/0", "0**-1", "sqrt(-1)", "abc"]:
        try:
            print(bieu_thuc,"=", tinhtoan(bieu_thuc))
        except CalculatorError as e:
            print(bieu_thuc,"=>", e)
