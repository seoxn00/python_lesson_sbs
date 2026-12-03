# 잔액부족 에러를 정의함
class NotEnoughBalanceError(RuntimeError):
    def __init__(self):
        super().__init__('잔액이 부족합니다.')

class InvalidAmountError(RuntimeError):
    def __init__(self):
        super().__init__('출금액을 정상적으로 입력하세요.')


class BankAccount:
    company = '한국은행' # 클래스 변수

    def __init__(self, balance:int, number:str):
       
        self.balance = balance  # 인스턴스 변수
        self.number = number
    
    def income(self, amount:int):

        self.balance += amount

    def withdraw(self, amount:int):
        '''
        출금가능: self.balance(잔액)가 amount(출금액)보다 크거나 같아야 한다.
        성공하면 잔액과 출금액을 반환한다.
        '''
        # 예외를 유발시킴
        if self.balance < amount:
            # raise Exception 객체
            raise NotEnoughBalanceError()

        if amount == 0:
            raise InvalidAmountError()

        self.balance -= amount
        return self.balance, amount

        # if self.balance >= amount:
        #     self.balance -= amount
        #     return self.balance, amount # 정상적인 경우에는 여기서 빠져나간다.

        # # 여기로 오면 잔액이 출금액보다 작음
        # print('잔액이 부족하여 출금할 수 없습니다.')
        # return None

    def show_info(self):
    
        print(f'{self.number}계좌의 잔고는 {self.balance}원 입니다.')

    
    # object 클래스의 매서드 재정의(override)
    # BankAccount 객체를 출력하면 계좌번호: xxxxxx, 잔고:xxxx원 와 같이 나오도록 지원하세요.

    def __repr__(self):
        return f'계좌번호: {self.number}, 잔고:{self.balance}원'

    # BankAccount 객체를 서로 비교했을 때 계좌번호와 잔고가 같다면 서로 같은 계좌임을 인정하는 코드를 추가하세요.

    def __eq__(self, target):
        if not isinstance(target, BankAccount):
            return False
        return self.number == target.number and self.balance == target.balance

    def __add__(self, other):
        assert(isinstance(other, BankAccount))
        ret = BankAccount('', self.balance + other.balance)
        return ret

    def __sub__(self, other):
        assert(isinstance(other, BankAccount))
        ret = BankAccount('', self.balance - other.balance)
        return ret


if __name__ == '__main__':
    ba1 = BankAccount(1000, '12345') #초기 예금액 1000원
    # ba1.withdraw(3000) is None: #출금 3000원 시도
    # print('잔액부족')
    try:
        ba1.withdraw(3000)
        print(ba1)
    except (NotEnoughBalanceError, InvalidAmountError) as e:
        print(e)
    
    
