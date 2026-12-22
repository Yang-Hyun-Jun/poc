"""드래프트 01 수치 검증: f=(x-s)(x-s-c)(x-s-2c)^2 꼴(근 사슬)과 자명한 f>=0 꼴에 대해
g=f*sgn f(x-c)를 만들고, M(t)=max_[t,t+3] g 의 영점 집합과 t=-1에서의 미분가능성을 확인한다."""
import math
def mk(s, c):
    f = lambda x: (x-s)*(x-s-c)*(x-s-2*c)**2
    def g(x):
        if f(x) == 0: return 0.0
        a = f(x-c)
        if a == 0: a = f(x-c+1e-7)  # 짝수 중근에서는 부호가 안 바뀌므로 옆 값의 부호를 쓴다(연속 확장)
        return f(x) * (1 if a > 0 else -1)
    return f, g
def M(g, t, n=1500):
    return max(g(t + 3*k/n) for k in range(n+1))
def zero_set(g, lo=-12, hi=12, h=0.01):
    ts = [lo + k*h for k in range(int((hi-lo)/h)+1)]
    Z = [t for t in ts if abs(M(g, t)) < 1e-9]
    if not Z: return "공집합"
    segs, st = [], Z[0]
    for a, b in zip(Z, Z[1:]):
        if b - a > h*1.5: segs.append((round(st, 2), round(a, 2))); st = b
    segs.append((round(st, 2), round(Z[-1], 2))); return segs
def diff_at(g, t0, e=1e-3):
    L = (M(g, t0) - M(g, t0-e))/e; R = (M(g, t0+e) - M(g, t0))/e
    return round(L, 3), round(R, 3)
# 1) 정답 후보: c=2, s=-2  /  거울상 c=-2, s=2
for s, c in [(-2, 2), (2, -2)]:
    f, g = mk(s, c)
    print(f"s={s}, c={c}: 영점집합 {zero_set(g)}, t=-1 좌우미분 {diff_at(g,-1)}, t=-2 좌우미분 {diff_at(g,-2)}, g(5)={g(5)}")
# 2) |c|를 바꿨을 때 영점집합 모양 (m0=0 고정: s=-c)
for d in [1, 1.5, 1.8, 2, 2.5, 3, 3.5]:
    f, g = mk(-d, d); print(f"d={d}: {zero_set(g)}")
# 3) 자명한 갈래 f>=0 예: f=(x^2+1)^2, (x-1)^2(x+1)^2 → g=f, 영점집합
for name, F in [("(x^2+1)^2", lambda x:(x*x+1)**2), ("(x-1)^2(x+1)^2", lambda x:(x-1)**2*(x+1)**2)]:
    print(name, zero_set(F))
# 4) g의 연속성(사슬 꼴): 전환점 근처 점프 확인
f, g = mk(-2, 2); print("연속성 확인 max|g(x+1e-6)-g(x)|:", max(abs(g(x/100+1e-6)-g(x/100)) for x in range(-800, 800)))

# 5) 직접 조건 'g는 x=0에서 미분가능하지 않다' → 가운데 근 m0=s+c=0 → s=-2. 답 후보
f, g = mk(-2, 2)
for x in [3, 5, 1, -1]: print(f"g({x})={g(x)}", end="  ")
print("\nM(0)=", round(M(g, 0), 4), "M(1)=", round(M(g, 1), 4))
