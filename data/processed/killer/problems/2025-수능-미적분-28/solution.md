28. 출제의도 : 정적분으로 나타낸 넓이와 그 도함수를 이용하여 함숫값과 미분계수를 구할 수 있는가?

정답풀이 :
접선과 곡선의 위치 관계를 알기 위해 $f''(x)$의 부호를 살펴보자.
$$f''(x)=-1-2xe^{1-x^2}$$
이므로 $x>0$에서 $f''(x)<0$이고, 곡선 $y=f(x)$는 $x>0$에서 위로 볼록하다.
따라서 $0\le x\le t$에서 점 $(t,\ f(t))$에서의 접선은 곡선 $y=f(x)$보다 위쪽에 있거나 만난다.
접선의 방정식은 $y=f'(t)(x-t)+f(t)$이므로
$$\begin{aligned}g(t)&=\int_0^t\{f'(t)(x-t)+f(t)-f(x)\}\,dx\\&=-\frac{t^2}{2}f'(t)+tf(t)-\int_0^tf(x)\,dx\end{aligned}$$ ⋯⋯ ㉠
㉠의 양변을 $t$에 대하여 미분하면
$$\begin{aligned}g'(t)&=-tf'(t)-\frac{t^2}{2}f''(t)+f(t)+tf'(t)-f(t)\\&=-\frac{t^2}{2}f''(t)\end{aligned}$$
이므로
$$g'(1)=-\frac12f''(1)=-\frac12(-1-2)=\frac32$$
한편, $f'(1)=-1+e^0=0$이고 부분적분법에 의하여
$$\int_0^1f(x)\,dx=\Big[xf(x)\Big]_0^1-\int_0^1xf'(x)\,dx=f(1)-\int_0^1xf'(x)\,dx$$
이므로 ㉠에서
$$\begin{aligned}g(1)&=-\frac12f'(1)+f(1)-\int_0^1f(x)\,dx\\&=\int_0^1xf'(x)\,dx\\&=\int_0^1\left(-x^2+xe^{1-x^2}\right)dx\\&=\left[-\frac{x^3}{3}-\frac12e^{1-x^2}\right]_0^1\\&=-\frac13-\frac12+\frac e2=\frac e2-\frac56\end{aligned}$$
따라서
$$g(1)+g'(1)=\frac e2-\frac56+\frac32=\frac12e+\frac23$$

정답 ②
