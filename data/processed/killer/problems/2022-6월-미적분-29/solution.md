29. 출제의도 : 극대가 되는 점의 조건과 음함수의 미분법을 이용하여 미분계수를 구할 수 있는가?

정답풀이 :
$x>0$에서
$$f'(x)=\frac{2t\ln x}{x}-2x=\frac{2}{x}(t\ln x-x^2)$$
이다.
$\frac{2}{x}>0$이므로 $f'(x)$의 부호는 $h(x)=t\ln x-x^2$의 부호와 같다.
$h'(x)=\frac{t}{x}-2x$이므로 $h(x)$는 $0<x<\sqrt{\frac{t}{2}}$에서 증가하고, $x>\sqrt{\frac{t}{2}}$에서 감소한다.
$t>2e$이므로
$$h\left(\sqrt{\frac{t}{2}}\right)=\frac{t}{2}\left(\ln\frac{t}{2}-1\right)>0$$
이고, $\lim_{x\to 0+}h(x)=-\infty$, $\lim_{x\to\infty}h(x)=-\infty$이므로 방정식 $h(x)=0$은 서로 다른 두 실근 $x_1$, $x_2$ $\left(x_1<\sqrt{\frac{t}{2}}<x_2\right)$를 갖는다.
$f'(x)$의 부호는 $x=x_1$의 좌우에서 음에서 양으로, $x=x_2$의 좌우에서 양에서 음으로 바뀌므로 $f(x)$는 $x=x_2$에서 극대이다.
즉, $g(t)$는 $h(x)=0$의 두 실근 중 큰 근이고
$$t\ln g(t)=\{g(t)\}^2 \quad ⋯⋯ ㉠$$
을 만족시킨다.

$g(\alpha)=e^2$을 ㉠에 대입하면 $2\alpha=e^4$이므로 $\alpha=\frac{e^4}{2}$이다.
이때 $\sqrt{\frac{\alpha}{2}}=\frac{e^2}{2}<e^2$이므로 $e^2$은 두 실근 중 큰 근이 되어 조건을 만족시킨다.

㉠의 양변을 $t$에 대하여 미분하면
$$\ln g(t)+\frac{t\,g'(t)}{g(t)}=2g(t)g'(t)$$
$t=\alpha$를 대입하면
$$2+\frac{e^4}{2}\times\frac{g'(\alpha)}{e^2}=2e^2g'(\alpha)$$
$$2=\left(2e^2-\frac{e^2}{2}\right)g'(\alpha)=\frac{3e^2}{2}g'(\alpha)$$
이므로 $g'(\alpha)=\frac{4}{3e^2}$이다.
따라서
$$\alpha\times\{g'(\alpha)\}^2=\frac{e^4}{2}\times\frac{16}{9e^4}=\frac{8}{9}$$
이므로 $p=9$, $q=8$이고
$$p+q=17$$

정답 17
