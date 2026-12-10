21. 출제의도 : 접선의 방정식과 역함수의 미분법을 이용하여 미분계수를 구할 수 있는가?

정답풀이 :
$f(x)=\dfrac{\ln x}{x}$에서
$$f'(x)=\frac{1-\ln x}{x^2},\quad f''(x)=\frac{2\ln x-3}{x^3}$$
이다.
기울기가 $t$인 직선이 곡선 $y=f(x)$에 $x=g(t)$에서 접하므로
$$f'(g(t))=t \quad\cdots\cdots ㉠$$
이다.

먼저 원점에서 그은 접선의 접점을 구하자.
접점의 $x$좌표를 $s$라 하면 접선의 방정식은 $y=f'(s)(x-s)+f(s)$이고, 이 직선이 원점을 지나므로
$$f(s)=sf'(s),\quad \frac{\ln s}{s}=\frac{1-\ln s}{s}$$
에서 $\ln s=\dfrac12$, 즉 $s=\sqrt e$이다.
따라서
$$a=f'(\sqrt e)=\frac{1-\frac12}{e}=\frac{1}{2e}$$
이다.

이제 $g(a)$가 $\sqrt e$인지 확인하자.
$0<x<e$에서 $f'(x)>0$이고 $f''(x)<0$이므로 $f'(x)$는 감소하며, $x\ge e$에서 $f'(x)\le0$이다.
즉, $f'(x)=a$ $(a>0)$를 만족시키는 $x$는 $0<x<e$에서 하나뿐이므로 $g(a)=\sqrt e$이다.

㉠의 양변을 $t$에 대하여 미분하면
$$f''(g(t))\,g'(t)=1$$
이므로
$$g'(a)=\frac{1}{f''(\sqrt e)}=\frac{1}{\dfrac{1-3}{e\sqrt e}}=-\frac{e\sqrt e}{2}$$
이다.
따라서
$$a\times g'(a)=\frac{1}{2e}\times\left(-\frac{e\sqrt e}{2}\right)=-\frac{\sqrt e}{4}$$

정답 ②
