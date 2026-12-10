30. 출제의도 : 곱의 미분법과 부분적분법을 이용하여 정적분의 값을 구할 수 있는가?

정답풀이 :
주어진 등식에서 로그의 진수가 양수이므로 $\dfrac{g(x)}{1+xf'(x)}>0$이고,
$$e^{f(x)}=\frac{g(x)}{1+xf'(x)}$$
이다.
즉,
$$g(x)=e^{f(x)}+xf'(x)e^{f(x)}$$
이다.

우변이 어떤 함수의 도함수인지 살펴보자.
곱의 미분법에 의하여
$$\left\{xe^{f(x)}\right\}'=e^{f(x)}+x\times f'(x)e^{f(x)}$$
이므로
$$g(x)=\left\{xe^{f(x)}\right\}'\ \cdots\cdots ㉠$$
이다.

$f(1)=4\ln2$이므로 $e^{f(1)}=2^4=16$이다.
㉠에서
$$\int_1^2g(x)\,dx=\Big[xe^{f(x)}\Big]_1^2=2e^{f(2)}-16=34$$
이므로 $e^{f(2)}=25$이다.

구하는 값을 $I=\displaystyle\int_1^2xe^{f(x)}\,dx$라 하자.
㉠과 부분적분법에 의하여
$$\begin{aligned}\int_1^2xg(x)\,dx&=\int_1^2x\left\{xe^{f(x)}\right\}'dx\\&=\Big[x\times xe^{f(x)}\Big]_1^2-\int_1^2xe^{f(x)}\,dx\\&=(4\times25-1\times16)-I\\&=84-I\end{aligned}$$
이다.
$\displaystyle\int_1^2xg(x)\,dx=53$이므로 $84-I=53$이다.

따라서 $\displaystyle\int_1^2xe^{f(x)}\,dx=31$

정답 31
