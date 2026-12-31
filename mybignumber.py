import logging

logging.basicConfig(level=logging.INFO)

class MyBigNumber:
    def num(self, stn1: str, stn2: str) -> str:
        a = max(len(stn1), len(stn2))
        sum=""
        remember=0
        cal=0
        for i in range(1,a+1):
            if len(stn1)<i:
                cal = 0+int(stn2[-i])+remember
            elif len(stn2)<i:
                cal = int(stn1[-i])+0+remember
            else:
                cal=int(stn1[-i])+int(stn2[-i])+remember
            remember=cal//10
            sum=str((cal%10))+sum
            logging.info(f"Step {i}: calculate={cal}, remember={remember}, sum={sum}")
        if remember>0:
            sum=str(remember)+sum
        return sum