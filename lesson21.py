'''
File I/O

Text File: Source Code, 메모장에서 읽고 쓸 수 있는 파일
Binary File: Text File 형식이 아닌 모든 파일 형식, Image File, HWP(한글), ...

open mode:
1. r: read, 파일을 읽기 모드로 연다. 지장한 파일이 없으면 에러가 발생한다.
2. w: write, 파일을 쓰기(저장) 모드로 연다. 항상 새파일로 만든다.
3. a: append, 파일에 데이터를 추가(저장)하는 모드로 연다. 파일이 있으면 a모드고, 없으면 w모드로 연다.

t: text file
b: binary file
'''
from PIL import Image


def write_text_file(filename:str, text:list[str]):
    # 파일을 쓰기 모드로 연다.
    # f = open(filename, 'wt', encoding='utf-8')
    with open(filename, 'wt', encoding='utf-8') as f:
    # 파일에 텍스트 데이터를 쓴다(save)
    # f.write('안녕하세요\n')
    # f.write('파이썬 프로그램으로 저장한 파일입니다\n')
    # f.write('안녕히 가세요\n')
        for s in text:
            s += '\n'   #문자열 끝에 '\n'을 추가시킴
            f.write(s)  # 문자열을 파일에 저장

    print('저장, 완료')
    # 파일을 열었으면 반드시 닫아주거야 한다
    # f.close()

def read_text_file(filename:str):
    '''파일로부터 텍스트를 읽어서 콘솔화면에 출력하기'''
    with open(filename, 'rt', encoding='utf-8') as f:
        size = 8 # 8글자씩 읽음+
        while True:
            # txt = f.read(size) #읽어서 txt라는 변수에 저장
            txt = f.readline() #\n 나올때까지 돌린다...
            if txt == '':
                break
            print(txt, end='')

def copy_file(source:str, dest:str):
    with open(source, 'rb') as fs: #원본
        with open(dest, 'wb') as fd: #복사본
            buf_size = 4096 #4kb
            while True:
                bin = fs.read(buf_size)
                if not bin: # bin에 아무 내용도 읽지 못했다면
                    break #while 반목문을 빠져나감

                fd.write(bin)

    print('파일 복사 완료')







if __name__ == '__main__':
    li_text = [] #빈 리스트를 생성

    # while True: # 무한 반복문 설정
    #     txt = input('저장할 문자열을 입력하세요(x를 입력하면 종료) >>> ')
    #     if txt == 'x' or txt == 'X':
    #         break

    #     li_text.append(txt)

    # write_text_file('test.txt', li_text)

    # read_text_file('test.txt')
    # copy_file('KakaoTalk_Setup.exe', 'kko.exe')

    im = Image.open('pillow.png')
    im.show()
    im = Image.open('riku.jpg')
    im.show()





