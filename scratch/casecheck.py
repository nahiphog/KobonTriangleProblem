def table(T):
    print("T",T,"3T",3*T)
    for t3 in range(1,7):
        S=224-3*t3
        # sh bound
        shmax=2*t3
        mmax=S+shmax-3*T
        # needed m for contradiction: 16-3t3-q <= 2m with q<=m => 16-3t3-m <=2m => m >= (16-3t3)/3
        need=(16-3*t3+2)//3  # ceil
        print(f"t3={t3} S={S} shmax={shmax} m_max={mmax} m_min_needed={need} contradiction={mmax<need}")
    print()
table(73)
table(74)
# specific report claim T=74 t3=1
S=224-3; print("T74 t3=1: m =",S,"+ sh -",3*74,"= sh",S-3*74)
print("m>=5 -> sh >=",5-(S-3*74))
print("if S=224: m=2+sh; m>=5 -> sh>=3")
