# ledger-limited cleanup on apt: user already has an unrelated orphan that must survive
import sys; sys.path.insert(0,"/opt/s"); import adapters,re,json
a=adapters.native(); N="git gh ripgrep tmux zsh neovim podman postgresql".split()
a.apply("install",["cowsay"]); adapters.run("apt-mark","auto","cowsay")   # pre-existing orphan
base=a.inventory(); a.apply("install",N); ledger=set(a.inventory())-set(base); a.apply("remove",N)
sim=set(re.findall(r"^Remv (\S+)",adapters.run("apt-get","-s","autoremove"),re.M))
mine=sorted(x for x in sim if x.removesuffix(":amd64") in ledger)
a.apply("remove",mine); end=a.inventory()
print("RESULT "+json.dumps({"case":"cleanup","ledger":len(ledger),"native_autoremove_would_also_take":sorted(sim-set(mine)),"left":sorted(set(end)-set(base)),"lost":sorted(set(base)-set(end))}))
