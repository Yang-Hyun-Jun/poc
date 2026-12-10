28. 출제의도 : 로그의 정의와 밑의 변환을 이용하여 조건을 만족시키는 값을 구할 수 있는가?

정답풀이 :
조건 (가)의 세 식의 값을 $t$라 하자.
$$3^a=5^b=k^c=t$$
$a>0$이므로 $t=3^a>1$이다.
또 $c>0$이고 $k^c=t>1$이므로 $k>1$이다.
따라서 로그의 정의에 의하여
$$a=\log_3 t,\quad b=\log_5 t,\quad c=\log_k t$$
이고, 밑의 변환에 의하여
$$\frac{1}{a}=\log_t 3,\quad \frac{1}{b}=\log_t 5,\quad \frac{1}{c}=\log_t k \quad ⋯⋯ ㉠$$
이다.

조건 (나)를 $a$, $b$, $c$ 사이의 관계식으로 바꾸어 보자.
$$\log c=\log(2ab)-\log(2a+b)=\log\frac{2ab}{2a+b}$$
이므로
$$c=\frac{2ab}{2a+b}$$
이다.
양변의 역수를 취하면
$$\frac{1}{c}=\frac{2a+b}{2ab}=\frac{1}{b}+\frac{1}{2a}$$
이다.
이 식에 ㉠을 대입하면
$$\log_t k=\log_t 5+\frac{1}{2}\log_t 3$$
$$=\log_t 5+\log_t\sqrt{3}$$
$$=\log_t 5\sqrt{3}$$
이므로 $k=5\sqrt{3}$이다.
이는 $k>1$을 만족시킨다.
따라서
$$k^2=(5\sqrt{3})^2=75$$

정답 75
