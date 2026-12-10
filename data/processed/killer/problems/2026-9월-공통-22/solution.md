22. 출제의도 : 로그함수의 그래프와 직선 $y=x$에 대한 대칭이동을 이용하여 사각형의 넓이를 구할 수 있는가?

정답풀이 :
두 점 $\mathrm{A}$, $\mathrm{B}$의 좌표를 각각 $(a,\ \log_2 a)$, $(b,\ \log_2 b)$ (단, $a>0$, $b>0$, $a\neq b$)라 하자.
직선 $\mathrm{AP}$는 직선 $y=x$에 수직이므로 기울기가 $-1$이고 점 $\mathrm{A}$를 지나므로
$$y=-x+a+\log_2 a$$
점 $\mathrm{Q}$의 좌표는 $(\log_2 b,\ b)$이므로 직선 $\mathrm{BQ}$도 직선 $y=x$에 수직이고 기울기가 $-1$이다.
따라서 직선 $\mathrm{BQ}$는
$$y=-x+b+\log_2 b$$
조건 (가)에서
$$(a-b)+(\log_2 a-\log_2 b)=\frac{13}{2} \quad\cdots\cdots ㉠$$
조건 (나)에서
$$\frac{\log_2 a-\log_2 b}{a-b}=\frac{6}{7} \quad\cdots\cdots ㉡$$
$a-b=u$, $\log_2 a-\log_2 b=v$라 하면 ㉡에서 $v=\dfrac{6}{7}u$이고, 이를 ㉠에 대입하면
$$\frac{13}{7}u=\frac{13}{2},\quad u=\frac{7}{2},\quad v=3$$
$\log_2\dfrac{a}{b}=3$에서 $a=8b$이므로 $a-b=7b=\dfrac{7}{2}$이다.
따라서 $b=\dfrac{1}{2}$, $a=4$이고
$$\mathrm{A}(4,\ 2),\quad \mathrm{B}\left(\frac{1}{2},\ -1\right),\quad \mathrm{Q}\left(-1,\ \frac{1}{2}\right)$$
직선 $\mathrm{AP}$는 $y=-x+6$이므로 직선 $y=x$와의 교점은 $\mathrm{P}(3,\ 3)$이다.

이제 사각형 $\mathrm{APQB}$의 넓이를 구하자.
두 직선 $\mathrm{AP}$, $\mathrm{BQ}$는 기울기가 모두 $-1$로 서로 평행하므로 사각형 $\mathrm{APQB}$는 사다리꼴이다.
$$\overline{\mathrm{AP}}=\sqrt{1^2+1^2}=\sqrt{2},\quad \overline{\mathrm{BQ}}=\sqrt{\left(\frac{3}{2}\right)^2+\left(\frac{3}{2}\right)^2}=\frac{3\sqrt{2}}{2}$$
사다리꼴의 높이는 두 평행한 직선 $x+y-6=0$, $x+y+\dfrac{1}{2}=0$ 사이의 거리이므로 직선 $x+y+\dfrac{1}{2}=0$ 위의 점 $\mathrm{B}$와 직선 $x+y-6=0$ 사이의 거리와 같다.
$$\frac{\left|\frac{1}{2}-1-6\right|}{\sqrt{2}}=\frac{13}{2\sqrt{2}}$$
따라서 사각형 $\mathrm{APQB}$의 넓이는
$$\frac{1}{2}\times\left(\sqrt{2}+\frac{3\sqrt{2}}{2}\right)\times\frac{13}{2\sqrt{2}}=\frac{1}{2}\times\frac{5\sqrt{2}}{2}\times\frac{13}{2\sqrt{2}}=\frac{65}{8}$$
이다.
$p=8$, $q=65$는 서로소인 자연수이므로
$$p+q=8+65=73$$

정답 73
