30. 출제의도 : 다항함수의 미분계수와 인수정리를 이용하여 함숫값을 구할 수 있는가?

정답풀이 :
$h(x)=f(x)-g(x)$라 하자.
$f(x)$는 최고차항의 계수가 $1$인 삼차함수이고 $g(x)$는 이차함수이므로 $h(x)$는 최고차항의 계수가 $1$인 삼차함수이다.
조건 (가)에서 $h(\alpha)=0$, $h'(\alpha)=0$이므로 $h(x)$는 $(x-\alpha)^2$으로 나누어떨어진다.
따라서
$$h(x)=(x-\alpha)^2(x-\gamma) \quad (\gamma\text{는 상수}) \quad\cdots\cdots ㉠$$
로 놓을 수 있다.

먼저 $\alpha$와 $\beta$ 사이의 관계를 구하자.
$g(x)$는 최고차항의 계수가 $2$인 이차함수이므로 $g'(x)=4x+c$ ($c$는 상수) 꼴이다.
조건 (가), (나)에서 $g'(\alpha)=-16$, $g'(\beta)=16$이므로
$$g'(\beta)-g'(\alpha)=4(\beta-\alpha)=32$$
$$\beta=\alpha+8$$

또 조건 (나)에서 $h'(\beta)=f'(\beta)-g'(\beta)=0$이다.
㉠에서
$$h'(x)=2(x-\alpha)(x-\gamma)+(x-\alpha)^2=(x-\alpha)(3x-\alpha-2\gamma)$$
$\beta\neq\alpha$이므로 $h'(\beta)=0$이려면 $3\beta-\alpha-2\gamma=0$이어야 한다.
$$\gamma=\frac{3\beta-\alpha}{2}=\frac{3(\alpha+8)-\alpha}{2}=\alpha+12$$
따라서 $h(x)=(x-\alpha)^2(x-\alpha-12)$이다.

$\beta+1=\alpha+9$이므로
$$g(\beta+1)-f(\beta+1)=-h(\alpha+9)$$
$$=-9^2\times(9-12)$$
$$=243$$

정답 243
