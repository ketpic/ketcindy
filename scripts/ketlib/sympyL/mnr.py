# -*- coding: utf-8 -*-
import sympy as sp
import math

# =========================================================
# Global variables
# =========================================================
mAng = nAng = inR = None
edgeLeft = edgL = edgeRight = edgR = edgeBottom = edgB = None
cirR = angT = exRa = exRb = exRc = area = halfPer = half = None
inCenter = inC = None
vertexLeft = verL = vtxL = None
vertexRight = verR = vtxR = None
vertexTop = verT = vtxT = None
cirCenter = cirC = None
barCenter = barC = None
ortCenter = ortC = None
exCentera = exCa = None
exCenterb = exCb = None
exCenterc = exCc = None

sliderVector = [sp.S(0), sp.S(0)]
rotCenter = [sp.S(0), sp.S(0)]
rotCS = [sp.S(1), sp.S(0)]

# =========================================================
# numerf, denomf, frfactor, ratev, etc
# =========================================================

def numerf(f):
    """有理式の分子を因数分解して返す"""
    return sp.factor(sp.numer(sp.cancel(f)))

def Numerf(f):
    return numerf(f)

def denomf(f):
    """有理式の分母を因数分解して返す"""
    return sp.factor(sp.denom(sp.cancel(f)))

def Denom(f):
    return denomf(f)

def frfactor(f):
    """有理式を分子分母それぞれ因数分解した形で返す"""
    return numerf(f) / denomf(f)

def frfactorL(fL):
    """リストの各要素にfrfactorを適用"""
    return [frfactor(f) for f in fL]

def frfactorsqr(expr):
    """
    分数式の分子と分母それぞれを A + B*sqrt(C) の形に整理して因数分解する。
    リスト（点の座標など）が渡された場合は要素ごとに処理する。
    """
    if isinstance(expr, (list, tuple)):
        return [frfactorsqr(e) for e in expr]

    frac = sp.together(expr)
    num, den = sp.fraction(frac)
    return factorsqr(num) / factorsqr(den)

def Frfactorsqr(expr):
    return frfactorsqr(expr)
    
def ratev(eq, rep):
    """代入してから式を整理 (eqがリストの場合にも対応、repは辞書またはペアのリスト)"""
    # rep が extractSqr の結果のような [[元の式, 新しい式], ...] の場合、辞書に変換
    if isinstance(rep, list) and len(rep) > 0 and isinstance(rep[0], list):
        rep = dict(rep)
        
    # eq がリストやタプルの場合は、各要素に対して subs と simplify を適用
    if isinstance(eq, (list, tuple)):
        return [sp.simplify(e.subs(rep)) for e in eq]
        
    # eq が単一の数式の場合
    return sp.simplify(eq.subs(rep))
    
def Ratev(eq, rep):
    return ratev(eq, rep)

def sbsv(eq, rep):
    """代入のみを行い、式の自動整理(simplify)を行わない (eqがリストの場合にも対応)"""
    if isinstance(rep, list) and len(rep) > 0 and isinstance(rep[0], list):
        rep = dict(rep)
        
    if isinstance(eq, (list, tuple)):
        return [e.subs(rep) for e in eq]
        
    return eq.subs(rep)
    
def frev(eq, rep):
    """代入後、frfactorで整理"""
    return frfactor(ratev(eq, rep))

def ratevL(eqL, rep):
    return [ratev(eq, rep) for eq in eqL]

def frevL(eqL, rep):
    return [frev(eq, rep) for eq in eqL]

def frsbsL(vL, sol):
    return [frevL(v, sol) for v in vL]

def disc(eq, v):
    """変数 v に関する2次方程式 eq の判別式"""
    eqe = sp.expand(eq)
    p = sp.Poly(eqe, v)
    c = p.all_coeffs()
    if len(c) == 3:
        v2, v1, v0 = c
        return frfactor(v1**2 - 4*v2*v0)
    return 0

# =========================================================
# 角度・三角関数関連
# =========================================================

def angtan(m):
    return float(2 * math.atan(m) * 180 / math.pi)

def tanang(t):
    return float(math.tan(t / 2 * math.pi / 180))

def supA(m):
    return sp.cancel(1 / m)

def comA(m):
    return sp.cancel((1 - m) / (m + 1))

def Hokaku(m):
    return supA(m)

def Yokaku(m):
    return comA(m)

def plusA(m1, m2):
    return sp.cancel((m1 + m2) / (1 - m2 * m1))

def minusA(m1, m2):
    return sp.cancel((m1 - m2) / (1 + m2 * m1))

def timesA(nn, m):
    mm = m
    for _ in range(2, nn + 1):
        mm = plusA(mm, m)
    return mm

# =========================================================
# ベクトル・幾何関連
# =========================================================

def edge(A, B):
    out = frfactor(lenSeg2(A, B))
    return frfactor(sp.sqrt(out))

def edg2m(c, a, b):
    cs = (a**2 + b**2 - c**2) / (2*a*b)
    out = sp.sqrt(frfactor((1 - cs) / (1 + cs)))
    return frfactor(out)

def m2edg(m, a, b):
    cs = (1 - m**2) / (1 + m**2)
    out = sp.sqrt(frfactor(a**2 + b**2 - 2*a*b*cs))
    return frfactor(out)

def cos2m(c):
    out = sp.sqrt(frfactor((1 - c) / (1 + c)))
    return frfactor(out)

def dotProd(v1, v2):
    return sp.simplify(v1[0]*v2[0] + v1[1]*v2[1])

def normsq(v):
    return sp.simplify(v[0]**2 + v[1]**2)

def crossProd(v1, v2):
    return sp.simplify(v1[0]*v2[1] - v1[1]*v2[0])

def eqLine(pa1, pa2):
    X, Y = sp.symbols('X Y')
    if pa1[0] == pa2[0]:
        return X - pa1[0]
    else:
        slope = (pa2[1] - pa1[1]) / (pa2[0] - pa1[0])
        tmp = Y - (pa1[1] + slope * (X - pa1[0]))
        return numerf(tmp)

def meetLinell(line1, line2):
    X, Y = sp.symbols('X Y')
    sol = sp.solve([line1, line2], [X, Y])
    if sol:
        return [sp.radsimp(frfactor(sol[X])), sp.radsimp(frfactor(sol[Y]))]
    return []
"""
def meetLine(pts1, pts2):
    t, s = sp.symbols('t s')
    vec1 = [ (1-t)*pts1[0][0] + t*pts1[1][0], (1-t)*pts1[0][1] + t*pts1[1][1] ]
    vec2 = [ (1-s)*pts2[0][0] + s*pts2[1][0], (1-s)*pts2[0][1] + s*pts2[1][1] ]
    eqX = numerf(vec1[0] - vec2[0])# 261202
    eqY = numerf(vec1[1] - vec2[1])# 261202
    sol = sp.solve([eqX, eqY], [t, s], dict=True)
    if sol:
        sol_dict = sol[0]
        return [ sp.simplify(vec1[0].subs(sol_dict)), sp.simplify(vec1[1].subs(sol_dict)) ]
    return []
"""

def meetLine(pts1, pts2):
    """
    sp.solveを使わずに、2点ずつで定義された2直線の交点を公式から直接計算する
    """
    x1, y1 = pts1[0][0], pts1[0][1]
    x2, y2 = pts1[1][0], pts1[1][1]
    x3, y3 = pts2[0][0], pts2[0][1]
    x4, y4 = pts2[1][0], pts2[1][1]
    
    # クラメルの公式による分母
    den = (x1 - x2) * (y3 - y4) - (y1 - y2) * (x3 - x4)
    
    # 平行（分母が0）の場合は空リストを返す
    if den == 0:
        return []
        
    # X座標とY座標の分子
    numX = (x1*y2 - y1*x2) * (x3 - x4) - (x1 - x2) * (x3*y4 - y3*x4)
    numY = (x1*y2 - y1*x2) * (y3 - y4) - (y1 - y2) * (x3*y4 - y3*x4)
    
    # sp.cancel などの軽い約分処理だけで返す (sp.simplify は使わない)
    return [sp.cancel(numX / den), sp.cancel(numY / den)]

def meetLineD(pts1, pts2):
    a1, a2 = pts1[0][0], pts1[0][1]
    b1, b2 = pts1[1][0], pts1[1][1]
    c1, c2 = pts2[0][0], pts2[0][1]
    d1, d2 = pts2[1][0], pts2[1][1]

    dx1, dy1 = a1 - b1, a2 - b2
    dx2, dy2 = c1 - d1, c2 - d2
    det1 = a1*b2 - a2*b1
    det2 = c1*d2 - c2*d1

    den  = dx1*dy2 - dy1*dx2
    numX = det1*dx2 - dx1*det2
    numY = det1*dy2 - dy1*det2

    return [frfactorsqr(numX/den), frfactorsqr(numY/den)]
    #return [sp.cancel(numX/den), sp.cancel(numY/den)]
    
def lenSeg2(p1, p2=None):
    if p2 is not None:
        return sp.simplify((p2[0] - p1[0])**2 + (p2[1] - p1[1])**2)
    else:
        return sp.simplify(p1[0]**2 + p1[1]**2)

def lenSeg(p1, p2=None):
    return sp.simplify(sp.sqrt(lenSeg2(p1, p2)))

def vect(A, B):
    return [sp.simplify(B[0] - A[0]), sp.simplify(B[1] - A[1])]

def ptDirSeg(A, B, t):
    return [sp.simplify(A[0] + t*(B[0] - A[0])), sp.simplify(A[1] + t*(B[1] - A[1]))]


# =========================================================
# 図形の配置・移動 (大域変数を使用)
# =========================================================

def slide(v):
    return [sp.simplify(v[0] + sliderVector[0]), sp.simplify(v[1] + sliderVector[1])]

def rotate(v):
    x = v[0] - rotCenter[0]
    y = v[1] - rotCenter[1]
    c = rotCS[0]
    s = rotCS[1]
    u = [c*x - s*y, s*x + c*y]
    return [sp.simplify(u[0] + rotCenter[0]), sp.simplify(u[1] + rotCenter[1])]

def putTriangle(m, n, r):
    """
    m, n, r から三角形の諸量を計算し、すべて大域変数に格納する。
    戻り値は返さない。
    """
    global mAng, nAng, inR
    global edgeLeft, edgL, edgeRight, edgR, edgeBottom, edgB
    global cirR, angT, exRa, exRb, exRc, area, halfPer, half
    global inCenter, inC, vertexLeft, verL, vtxL
    global vertexRight, verR, vtxR, vertexTop, verT, vtxT
    global cirCenter, cirC, barCenter, barC, ortCenter, ortC
    global exCentera, exCa, exCenterb, exCb, exCenterc, exCc
    global sliderVector, rotCenter, rotCS
    
    mAng = m
    nAng = n
    inR = r
    
    # 辺の長さ (有理式として保持されるためルートが出ない)
    denom = 1 - m*n
    edgeLeft = r * (1 + m**2) / (m * denom)
    edgL = edgeLeft
    edgeRight = r * (1 + n**2) / (n * denom)
    edgR = edgeRight
    edgeBottom = r * (m + n) / (n * m)
    edgB = edgeBottom
    
    cirR = r * (m**2 + 1) * (n**2 + 1) / (4 * m * n * denom)
    angT = supA(plusA(m, n))
    exRa = r / (m * n)
    exRb = r * (m + n) / (m * denom)
    exRc = r * (m + n) / (n * denom)
    
    area = r**2 * (m + n) / (m * n * denom)
    halfPer = r * (m + n) / (m * n * denom)
    half = halfPer
    
    inCenter = [sp.S(0), sp.S(0)]
    inC = inCenter
    
    vertexLeft = [-r/m, -r]
    verL = vertexLeft
    vtxL = verL
    
    vertexRight = [r/n, -r]
    verR = vertexRight
    vtxR = verR
    
    vertexTop = [r*(n - m)/denom, r*(1 + m*n)/denom]
    verT = vertexTop
    vtxT = verT
    
    cirCenter = [r*(m - n)/(2*m*n), r*(m**2 + 3*m**2*n**2 + n**2 - 1)/(4*m*n*denom)]
    cirC = cirCenter
    
    barCenter = [r*(2*m*n - 1)*(n - m)/(3*m*n*denom), r*(3*m*n - 1)/(3*denom)]
    barC = barCenter
    
    ortCenter = [r*(n - m)/denom, r*(3*m**2*n**2 - m**2 - 2*m*n - n**2 + 1)/(2*m*n*denom)]
    ortC = ortCenter
    
    exCentera = [r*(m - n)/(m*n), -r*(m*n + 1)/(m*n)]
    exCa = exCentera
    
    exCenterb = [-r*(1 + m**2)/(m*denom), r*n*(1 + m**2)/(m*denom)]
    exCb = exCenterb
    
    exCenterc = [r*(1 + n**2)/(n*denom), r*m*(1 + n**2)/(n*denom)]
    exCc = exCenterc
    
    sliderVector = [sp.S(0), sp.S(0)]
    rotCenter = [sp.S(0), sp.S(0)]
    rotCS = [sp.S(1), sp.S(0)]

def putT(m, n, r):
    putTriangle(m, n, r)


def slideTriangle(A, B):
    global sliderVector, inCenter, inC
    global vertexLeft, verL, vtxL, vertexRight, verR, vtxR, vertexTop, verT, vtxT
    global cirCenter, cirC, barCenter, barC, ortCenter, ortC
    global exCentera, exCa, exCenterb, exCb, exCenterc, exCc
    
    sliderVector = [B[0]-A[0], B[1]-A[1]]
    
    inCenter = slide(inCenter)
    inC = inCenter
    vertexLeft = slide(vertexLeft)
    verL = vertexLeft
    vtxL = verL
    vertexRight = slide(vertexRight)
    verR = vertexRight
    vtxR = verR
    vertexTop = slide(vertexTop)
    verT = vertexTop
    vtxT = verT
    cirCenter = slide(cirCenter)
    cirC = cirCenter
    barCenter = slide(barCenter)
    barC = barCenter
    ortCenter = slide(ortCenter)
    ortC = ortCenter
    exCentera = slide(exCentera)
    exCa = exCentera
    exCenterb = slide(exCenterb)
    exCb = exCenterb
    exCenterc = slide(exCenterc)
    exCc = exCenterc

def slideT(A, B):
    slideTriangle(A, B)
    
def rotateTriangle(tr, centre):
    global rotCenter, rotCS
    global inCenter, inC
    global vertexLeft, verL, vtxL, vertexRight, verR, vtxR, vertexTop, verT, vtxT
    global cirCenter, cirC, barCenter, barC, ortCenter, ortC
    global exCentera, exCa, exCenterb, exCb, exCenterc, exCc
    
    # 回転中心と回転パラメータをセット
    rotCenter = centre
    rotCS = [(1 - tr**2)/(1 + tr**2), 2*tr/(1 + tr**2)]
    
    # 各点を回転させて大域変数を更新
    inCenter = rotate(inCenter)
    inC = inCenter
    vertexLeft = rotate(vertexLeft)
    verL = vertexLeft
    vtxL = verL
    vertexRight = rotate(vertexRight)
    verR = vertexRight
    vtxR = verR
    vertexTop = rotate(vertexTop)
    verT = vertexTop
    vtxT = verT
    cirCenter = rotate(cirCenter)
    cirC = cirCenter
    barCenter = rotate(barCenter)
    barC = barCenter
    ortCenter = rotate(ortCenter)
    ortC = ortCenter
    exCentera = rotate(exCentera)
    exCa = exCentera
    exCenterb = rotate(exCenterb)
    exCb = exCenterb
    exCenterc = rotate(exCenterc)
    exCc = exCenterc

def rotateT(tr, centre):
    rotateTriangle(tr, centre)
    
# =========================================================
# 不足していた関数の追加 (nthfactor, reduceD, inCircle など)
# =========================================================

def nthfactor(pol, kth):
    """因数分解された多項式のk番目の因数を取り出す"""
    factored = sp.factor(pol)
    if factored.func == sp.Mul:
        args = factored.args
        # マイナス符号などが先頭にある場合の処理 (Maximaに寄せる)
        if len(args) > 0 and args[0].is_Number and args[0] < 0:
            args = args[1:]
        
        if kth <= len(args):
            return args[kth - 1]
        else:
            return args[-1]
    else:
        return factored

def putTriangle_btm(m, n, btm):
    """底辺の長さ(btm)を指定して三角形を配置する"""
    # edgeBottom = r*(m + n)/(n*m) より r を逆算
    ans = sp.simplify(btm * n * m / (m + n))
    putTriangle(m, n, ans)

def reduceDegree(pL, z, stp):
    """2つの多項式の次数を減らす (Euclidの互除法的な処理)"""
    tmp1 = sp.expand(pL[0])
    tmp2 = sp.expand(pL[1])
    dg1 = sp.degree(tmp1, z)
    dg2 = sp.degree(tmp2, z)
    ctr = 1
    stpL = []
    
    while dg2 != 0 and dg1 != 0 and ctr <= stp:
        co1 = tmp1.coeff(z, dg1)
        co2 = tmp2.coeff(z, dg2)
        
        # 係数の最大公約数で割る
        tmp_gcd = sp.gcd(co1, co2)
        co1 = sp.simplify(co1 / tmp_gcd)
        co2 = sp.simplify(co2 / tmp_gcd)
        
        if dg2 < dg1:
            tmp1 = sp.expand(co2 * tmp1 - co1 * tmp2 * z**(dg1 - dg2))
            dg1 = sp.degree(tmp1, z)
        else:
            tmp2 = sp.expand(co2 * tmp1 * z**(dg2 - dg1) - co1 * tmp2)
            dg2 = sp.degree(tmp2, z)
            
        stpL.append([tmp1, tmp2])
        ctr += 1
        
    tmp1 = sp.factor(tmp1)
    tmp2 = sp.factor(tmp2)
    return [tmp1, tmp2, ctr, dg1, dg2, stpL]

def reduceD(pL, z, stp):
    return reduceDegree(pL, z, stp)

def inCircle(p1, p2, p3):
    """3点から内接円の半径と中心を求める"""
    a = sp.sqrt(normsq(vect(p2, p3)))
    b = sp.sqrt(normsq(vect(p3, p1)))
    c = sp.sqrt(normsq(vect(p1, p2)))
    s = (a + b + c) / 2
    S = sp.sqrt(s * (s - a) * (s - b) * (s - c))
    
    r = sp.simplify(S / s)
    cx = sp.simplify((a*p1[0] + b*p2[0] + c*p3[0]) / (2*s))
    cy = sp.simplify((a*p1[1] + b*p2[1] + c*p3[1]) / (2*s))
    
    return [r, [cx, cy]]

# =========================================================
# 共通接線 (commonTan, commonTanC)
# =========================================================

def commonTan(C1, r1, C2, r2, ch):
    """共通外接線 (ch=1 または 2 で選択)"""
    mL = sp.symbols('mL', real=True)
    
    # 円1のための三角形配置と移動
    putTriangle(mL, 1, r1)
    slideTriangle([0, 0], C1)
    pA1 = vertexTop
    pB1 = vertexLeft
    
    # 円2のための三角形配置と移動
    putTriangle(mL, 1, r2)
    slideTriangle([0, 0], C2)
    pA2 = vertexTop
    pB1_2 = vertexLeft # B1と同じ式になるはずですが念のため
    
    v1 = frfactorL(vect(pB1, pA1))
    v2 = frfactorL(vect(pB1, pA2))
    
    # 外積 = 0 の方程式
    temp = crossProd(v1, v2)
    eq = sp.expand(numerf(temp))
    
    # 2次方程式として mL を解く
    sol = sp.solve(eq, mL)
    
    # ch に応じて解を選択 (ch は 1 or 2 なのでインデックスは ch-1)
    ans_mL = sol[ch - 1] if len(sol) >= ch else sol[0]
    
    # 代入して結果を返す
    out_pA1 = [sp.radsimp(frfactor(pA1[0].subs(mL, ans_mL))), sp.radsimp(frfactor(pA1[1].subs(mL, ans_mL)))]
    out_pB1 = [sp.radsimp(frfactor(pB1[0].subs(mL, ans_mL))), sp.radsimp(frfactor(pB1[1].subs(mL, ans_mL)))]
    
    return [out_pA1, out_pB1]

def comTan(C1, r1, C2, r2, ch):
    return commonTan(C1, r1, C2, r2, ch)

def comTan1(C1, r1, C2, r2):
    return commonTan(C1, r1, C2, r2, 1)

def comTan2(C1, r1, C2, r2):
    return commonTan(C1, r1, C2, r2, 2)

def commonTanC(C1, r1, C2, r2, ch):
    """共通内接線 (ch=1 または 2 で選択)"""
    mL = sp.symbols('mL', real=True)
    
    putTriangle(mL, 1, r1)
    slideTriangle([0, 0], C1)
    pA1 = vertexTop
    pB1 = vertexLeft
    
    putTriangle(1, 1/mL, r2)
    slideTriangle([0, 0], C2)
    pA2 = vertexTop
    
    v1 = sp.simplify(vect(pB1, pA1))
    v2 = sp.simplify(vect(pB1, pA2))
    
    temp = crossProd(v1, v2)
    eq = sp.expand(numerf(temp))
    sol = sp.solve(eq, mL)
    
    ans_mL = sol[ch - 1] if len(sol) >= ch else sol[0]
    
    out_pA1 = [sp.radsimp(frfactor(pA1[0].subs(mL, ans_mL))), sp.radsimp(frfactor(pA1[1].subs(mL, ans_mL)))]
    out_pB1 = [sp.radsimp(frfactor(pB1[0].subs(mL, ans_mL))), sp.radsimp(frfactor(pB1[1].subs(mL, ans_mL)))]
    
    return [out_pA1, out_pB1]

def comTanC(C1, r1, C2, r2, ch):
    return commonTanC(C1, r1, C2, r2, ch)

def comTanC1(C1, r1, C2, r2):
    return commonTanC(C1, r1, C2, r2, 1)

def comTanC2(C1, r1, C2, r2):
    return commonTanC(C1, r1, C2, r2, 2)

def factorsqr(expr):
    """
    式の中に含まれるすべての sqrt(X) を抽出し、
    ルート同士の積（クロス項）が含まれていても安全に各係数を因数分解して再構築する。
    リスト（点や直線の座標など）が渡された場合、各要素に対して処理を行う。
    """
    # リストやタプルが渡された場合は要素ごとに再帰処理
    if isinstance(expr, (list, tuple)):
        return [factorsqr(e) for e in expr]

    sq_terms = list(expr.find(lambda x: isinstance(x, sp.Pow) and x.exp == sp.Rational(1, 2)))
    
    if not sq_terms:
        return sp.factor(expr)
        
    # 全ての sqrt を一括でダミー変数に置き換える
    dummy_subs = {}
    dummy_vars = []
    bases = []
    
    for i, sq_term in enumerate(sq_terms):
        s_i = sp.symbols(f's_dummy_{i}')
        dummy_vars.append(s_i)
        bases.append(sp.factor(sq_term.base))
        dummy_subs[sq_term] = s_i
        
    # 置き換えた式を展開して多項式の形にする
    expr_poly = sp.expand(expr.subs(dummy_subs))
    
    # SymPy の Poly を使って、ダミー変数を基底とした多項式として係数を一括抽出
    poly_expr = sp.Poly(expr_poly, *dummy_vars)
    poly_dict = poly_expr.as_dict()
    
    rebuilt_expr = 0
    for degrees, coeff in poly_dict.items():
        # 各項の係数を個別に因数分解
        term_expr = sp.factor(coeff)
        
        # 次数に応じて元の sqrt (中身を因数分解済み) を掛け直す
        for i, deg in enumerate(degrees):
            if deg == 1:
                term_expr *= sp.sqrt(bases[i])
            elif deg > 1:
                term_expr *= (sp.sqrt(bases[i]))**deg
                
        rebuilt_expr += term_expr
        
    return rebuilt_expr
    
# =========================================================
# 根号の有理式化・関係式による次数下げ (sub_t, reduce_t)
# =========================================================

def subsVar(expr, rep_var, rep_sq=None, factor_flag=True):
    """
    式またはリストに対し、根号置換(rep_sq) → 変数置換(rep_var) の順に代入して整理する。
    
    引数:
      expr        : 対象の数式、またはリスト・タプル（入れ子可）
      rep_var     : 変数の置換辞書（例: {m: mt, n: nt, r: rt}）
      rep_sq      : 根号の置換辞書（省略可。指定時は rep_var より先に適用）
      factor_flag : True なら frfactor で因数分解、False なら sp.cancel で約分のみ
    戻り値:
      置換・整理された数式、または元の構造を保ったリスト
    """
    if isinstance(expr, (list, tuple)):
        return [subsVar(e, rep_var, rep_sq, factor_flag) for e in expr]

    e = expr
    if rep_sq:
        e = e.subs(rep_sq)
    if rep_var:
        e = e.subs(rep_var)

    return frfactor(e) if factor_flag else sp.cancel(e)


def reduceRvar(expr, rel, var, factor_coeffs=True):
    """
    関係式 rel = 0 を用いて、有理式の分子・分母を変数 var について次数下げ・約分する。
    
    引数:
      expr          : 対象の数式、またはリスト・タプル（入れ子可）
      rel           : 次数下げに使う関係式（例: t**2 - (t1**2 + t2**2 + t3**2)）
      var           : 次数を下げたい変数（例: t）
      factor_coeffs : True なら分子・分母を var の多項式として各係数を個別に因数分解
                      False なら frfactor(num / den) で整理
    戻り値:
      次数下げ・整理された数式、または元の構造を保ったリスト
    """
    if isinstance(expr, (list, tuple)):
        return [reduceRvar(e, rel, var, factor_coeffs) for e in expr]

    num, den = sp.fraction(sp.together(expr))
    num = sp.rem(sp.expand(num), rel, var)
    den = sp.rem(sp.expand(den), rel, var)

    if not factor_coeffs:
        return frfactor(num / den)

    num, den = sp.fraction(sp.cancel(num / den))

    def _factor_poly(poly_expr):
        p = sp.Poly(sp.expand(poly_expr), var)
        res = sp.S(0)
        for deg, coeff in p.terms():
            res += sp.factor(coeff) * (var ** deg[0])
        return res

    return _factor_poly(num) / _factor_poly(den)
    
# =========================================================
# 代数拡大体での高速有理化・GCD約分・変換 (to_alg, reduce_alg, from_alg)
# =========================================================

def to_alg(expr, rep_fwd, rep_var=None):
    """
    式またはリストに対し、根号置換(rep_fwd) → 変数置換(rep_var) の順に代入して
    代数拡大体（多項式環ベース）の表現へ変換する。
    """
    if isinstance(expr, (list, tuple)):
        return [to_alg(e, rep_fwd, rep_var) for e in expr]

    res = expr
    if rep_fwd:
        res = res.subs(rep_fwd)
    if rep_var:
        res = res.subs(rep_var)
    return res


def reduce_alg(expr, root_var, sq_expr, base_vars):
    """
    root_var^2 = sq_expr の関係を用いて分母の root_var を有理化し、
    base_vars 上の多項式として分子・分母の高速 GCD 約分を行う。
    """
    if isinstance(expr, (list, tuple)):
        return [reduce_alg(e, root_var, sq_expr, base_vars) for e in expr]

    sq_poly = sp.Poly(sq_expr, *base_vars)
    num, den = sp.fraction(sp.together(expr))

    def _to_lin(pe):
        p = sp.Poly(pe, root_var)
        a, b = sp.S(0), sp.S(0)
        for (deg,), c in p.terms():
            q, rem_d = divmod(deg, 2)
            term = c * (sq_expr ** q)
            if rem_d == 0:
                a += term
            else:
                b += term
        return sp.Poly(a, *base_vars), sp.Poly(b, *base_vars)

    a1, b1 = _to_lin(num)
    a2, b2 = _to_lin(den)

    if not b2.is_zero:
        nr = a1 * a2 - b1 * b2 * sq_poly
        ni = b1 * a2 - a1 * b2
        nd = a2 * a2 - b2 * b2 * sq_poly
    else:
        nr, ni, nd = a1, b1, a2

    g = sp.gcd(sp.gcd(nr, ni), nd)
    if not g.is_one:
        nr = sp.exquo(nr, g)
        ni = sp.exquo(ni, g)
        nd = sp.exquo(nd, g)

    return (nr.as_expr() + ni.as_expr() * root_var) / nd.as_expr()


def from_alg(expr, rep_back, scale=1):
    """
    代数拡大体上の式またはリストに逆置換(rep_back)を適用し、
    必要に応じて係数(scale)を掛けて元の表現へ戻す。
    """
    if isinstance(expr, (list, tuple)):
        return [from_alg(e, rep_back, scale) for e in expr]

    return scale * expr.subs(rep_back)