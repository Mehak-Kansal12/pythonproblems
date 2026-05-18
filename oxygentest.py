def scan_o_m(modules):
    try:
        if not isinstance(modules,list):
            raise TypeError
        if len(modules)==0:
            raise ValueError
        stab_mod=[]
        for m in modules:
            valid_red=[]
            for v in m:
                if isinstance(v,(int,float)):
                    valid_red.append(v)
            if len(valid_red)>0:
                average=sum(valid_red)/len(valid_red)
                if average>120:
                    stab_mod.append(round(average))
        return tuple(stab_mod)
    except TypeError:
        return "Invalid Data Type"
    except ValueError:
        return "No Oxygen data found"
def main():
    data=[(145,138.4,129),(260,"BAD",255),(110,123,150)]
    res=scan_o_m(data)
    print(res)
if __name__=="__main__":
    main()                            