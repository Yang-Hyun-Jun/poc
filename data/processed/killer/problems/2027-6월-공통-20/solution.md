20. 출제의도 : 지수와 로그의 관계 및 로그의 성질을 이용하여 두 곡선의 교점과 관련된 값을 구할 수 있는가?

정답풀이 :
점 $\mathrm{P}(\alpha, \beta)$는 두 곡선 $y=b^x$, $y=-\log_b x$ 위의 점이므로
$\beta=b^{\alpha}$, $\beta=-\log_b\alpha$
이고, 첫 번째 식에서 $\alpha=\log_b\beta$이다.

$\alpha\beta^3=1$이므로
$$3\alpha-\beta=3\log_b\beta+\log_b\alpha=\log_b(\alpha\beta^3)=\log_b 1=0$$
이다.
즉, $\beta=3\alpha$이므로 직선 $\mathrm{OP}$의 기울기는
$$m=\frac{\beta}{\alpha}=\boxed{3}$$
이다.

$\alpha=\dfrac{\beta}{m}$이므로 $\beta^4=\beta\cdot\beta^3=m\alpha\beta^3=m=3$이다.
$\beta>0$이므로
$$\beta=\boxed{3^{\frac{1}{4}}}$$
이다.

$\beta=-\log_b\alpha$에서 $b^{-\beta}=\alpha$이므로 $b=\alpha^{-\frac{1}{\beta}}$이다.
로그의 밑의 변환을 이용하면
$$\begin{aligned}g(m)=-\log_b m&=-\frac{1}{\log_m b}\\&=-\frac{1}{-\frac{1}{\beta}\log_m\alpha}\\&=\frac{\beta}{\log_m\alpha}\end{aligned}$$
이다.
이때 $\alpha=\dfrac{\beta}{m}$이므로 $\log_m\alpha=\log_m\beta-1$이고,
$\beta=3^{\frac{1}{4}}$, $m=3$에서 $\log_m\beta=\dfrac{1}{4}$이다.
따라서
$$g(m)=\frac{\beta}{-1+\log_m\beta}=\frac{3^{\frac{1}{4}}}{-1+\frac{1}{4}}=\boxed{-\frac{4}{3}\times 3^{\frac{1}{4}}}$$
이다.

이상에서 $p=3$, $q=3^{\frac{1}{4}}$, $r=-\dfrac{4}{3}\times 3^{\frac{1}{4}}$이므로
$$p\times q\times r=3\times 3^{\frac{1}{4}}\times\left(-\frac{4}{3}\times 3^{\frac{1}{4}}\right)=-4\times 3^{\frac{1}{2}}$$
따라서 $(p\times q\times r)^2=16\times 3=48$

정답 48
