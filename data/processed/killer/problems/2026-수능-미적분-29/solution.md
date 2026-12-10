29. 출제의도 : 등비수열의 성질과 급수의 합을 이용하여 조건을 만족시키는 수열을 구할 수 있는가?

정답풀이 :
등차수열 $\{a_n\}$의 첫째항과 공차가 같으므로 이 값을 $d$ $(d\neq 0)$라 하면
$a_n=d+(n-1)d=dn$
이다.
주어진 조건에서
$b_{k+1}=\dfrac{1}{d}-1$, $b_{k+2}=\dfrac{1}{2d}-1$, $b_{k+3}=\dfrac{1}{3d}-1$
이고, 이 세 항은 등비수열의 연속한 세 항이므로 $(b_{k+2})^2=b_{k+1}b_{k+3}$이어야 한다.
$\dfrac{1}{d}=u$라 하면
$\left(\dfrac{u}{2}-1\right)^2=(u-1)\left(\dfrac{u}{3}-1\right)$
$\dfrac{u^2}{4}-u+1=\dfrac{u^2}{3}-\dfrac{4}{3}u+1$
$\dfrac{u^2}{12}-\dfrac{u}{3}=0$
$u(u-4)=0$
$u\neq 0$이므로 $u=4$, 즉 $d=\dfrac{1}{4}$이고 $a_n=\dfrac{n}{4}$이다.
이때 $b_{k+1}=3$, $b_{k+2}=1$, $b_{k+3}=\dfrac{1}{3}$이므로 수열 $\{b_n\}$의 공비는 $\dfrac{1}{3}$이고
$b_n=3\times\left(\dfrac{1}{3}\right)^{n-k-1}=3^{k+2-n}$
이다.

이제 주어진 부등식을 이용하여 $k$의 값을 구하자.
공비가 $\dfrac{1}{3}$이므로 급수 $\displaystyle\sum_{n=1}^{\infty}b_n$은 수렴하고
$$\sum_{n=1}^{\infty}b_n=\frac{3^{k+1}}{1-\frac{1}{3}}=\frac{3^{k+2}}{2}$$
또
$$\sum_{n=1}^{\infty}\frac{1}{a_na_{n+1}}=\sum_{n=1}^{\infty}\frac{16}{n(n+1)}=\lim_{m\to\infty}16\sum_{n=1}^{m}\left(\frac{1}{n}-\frac{1}{n+1}\right)=\lim_{m\to\infty}16\left(1-\frac{1}{m+1}\right)=16$$
두 급수가 모두 수렴하므로
$$\sum_{n=1}^{\infty}\left(b_n-\frac{1}{a_na_{n+1}}\right)=\frac{3^{k+2}}{2}-16$$
이다.
$0<\dfrac{3^{k+2}}{2}-16<30$에서 $32<3^{k+2}<92$이므로
$3^{k+2}=81$, 즉 $k=2$
따라서 $b_n=3^{4-n}$이고
$$\sum_{n=1}^{\infty}b_{2n}=\sum_{n=1}^{\infty}3^{4-2n}=\frac{9}{1-\frac{1}{9}}=\frac{81}{8}$$
$a_2=\dfrac{1}{2}$이므로
$a_2\times\displaystyle\sum_{n=1}^{\infty}b_{2n}=\dfrac{1}{2}\times\dfrac{81}{8}=\dfrac{81}{16}$
$p=16$, $q=81$이므로
$p+q=97$

정답 97
