29. 출제의도 : 삼각함수로 정의된 수열의 주기성과 등비급수의 합을 이용하여 등비수열의 항을 구할 수 있는가?

정답풀이 :
$\sin\frac{n}{2}\pi$, $\cos\frac{n}{2}\pi$는 $n$이 $4$ 늘어날 때마다 같은 값을 가지므로 $a_{n+4}=a_n$이다.
$n=1,\ 2,\ 3,\ 4$를 대입하면
$a_1=\alpha$, $a_2=-\beta$, $a_3=-\alpha$, $a_4=\beta$
$a_1\times a_2\times a_3\times a_4=\alpha^2\beta^2=4$이므로
$\alpha\beta=2$ 또는 $\alpha\beta=-2$ ⋯⋯ ㉠
또한 모든 자연수 $n$에 대하여
$a_{4n-2}=a_2=-\beta$, $a_{4n-3}=a_1=\alpha$

등비수열 $\{b_n\}$의 공비를 $r$라 하면 $b_n=b_1r^{n-1}$이다.
주어진 두 급수가 수렴하고 $\alpha\beta\ne 0$이므로 $-1<r<1$이어야 한다.
$\sum_{n=1}^{\infty}a_{4n-2}b_n=-\beta\times\frac{b_1}{1-r}=6$ ⋯⋯ ㉡
$\sum_{n=1}^{\infty}a_{4n-3}b_{2n}=\alpha\times\frac{b_1r}{1-r^2}=6$ ⋯⋯ ㉢
$b_1>0$, $1-r>0$이므로 ㉡에서 $-\beta>0$, 즉 $\beta<0$이다.
㉡에서 $\frac{b_1}{1-r}=-\frac{6}{\beta}$이므로 이를 ㉢에 대입하면
$\alpha\times\left(-\frac{6}{\beta}\right)\times\frac{r}{1+r}=6$
$-\alpha r=\beta(1+r)$
$r=-\frac{\beta}{\alpha+\beta}$ ⋯⋯ ㉣

㉠과 $\alpha>\beta$, $\beta<0$을 만족시키는 정수 $\alpha$, $\beta$의 순서쌍을 구하자.
$\alpha\beta=2$이면 $\alpha$, $\beta$가 모두 음수이므로 $(\alpha,\ \beta)=(-1,\ -2)$이다.
$\alpha\beta=-2$이면 $\alpha>0$이므로 $(\alpha,\ \beta)=(1,\ -2)$ 또는 $(2,\ -1)$이다.
각 경우에 ㉣로 $r$를 구하면 다음과 같다.
(i) $(\alpha,\ \beta)=(1,\ -2)$일 때, $r=-\frac{-2}{-1}=-2$이므로 $-1<r<1$을 만족시키지 않는다.
(ii) $(\alpha,\ \beta)=(2,\ -1)$일 때, $r=-\frac{-1}{1}=1$이므로 $-1<r<1$을 만족시키지 않는다.
(iii) $(\alpha,\ \beta)=(-1,\ -2)$일 때, $r=-\frac{-2}{-3}=-\frac{2}{3}$이므로 $-1<r<1$을 만족시킨다.
(i), (ii), (iii)에서 $\alpha=-1$, $\beta=-2$, $r=-\frac{2}{3}$이다.
㉡에서
$2\times\frac{b_1}{1+\frac{2}{3}}=6$, $b_1=5$
이고, 이는 $b_1>0$을 만족시킨다.
이때 ㉢의 좌변은 $(-1)\times\frac{5\times\left(-\frac{2}{3}\right)}{1-\frac{4}{9}}=\frac{10}{3}\times\frac{9}{5}=6$이므로 조건을 만족시킨다.
따라서
$b_1\times b_3=b_1\times b_1r^2=25\times\frac{4}{9}=\frac{100}{9}$
이므로 $p=9$, $q=100$이고
$p+q=109$

정답 109
