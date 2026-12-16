import hashlib
from pathlib import Path

p = Path(__file__).parent
src = (p / "SCUDEM_Foraging_v4.m").read_bytes()
assert (
    hashlib.sha256(src).hexdigest()
    == "3643be6f89bd4ab304f93c180ac848bd2752a16ee909775f012cfe7616e79d47"
)
s = src.decode().replace(
    "function bundle=SCUDEM_Foraging_v4(action,c)", "function bundle=measured(action,c)"
)


def add(key, new):
    global s
    assert s.count(key) == 1, key
    s = s.replace(key, new)


add("history=[0,x", "vis=false(2,K);shared=0;\nhistory=[0,x")
add("if ~isempty(at)", "if ~isempty(at)\n   vis(i,at)=true;")
add(
    "  positive=available(",
    """  if c.avoid && feed(3-i)>0 && numel(available(belief(i,available)~=-1))>1
   available=available(available~=feed(3-i));
  end
  positive=available(""",
)
add(
    " x=x+dt*uvel;",
    """ if feed(1)>0 && feed(1)==feed(2),shared=shared+dt;end
 x=x+dt*uvel;""",
)
add(
    "out.E=E;",
    """for i=1:2
 vis(i,:)=vis(i,:) | (sqrt(sum((w.p-x(i,:)).^2,2))<=c.radius+c.tol)';
end
out.shared=shared;out.both=sum(all(vis,1));out.distinct=sum(any(vis,1));out.empty=sum(all(vis,1)&w.F'==0);
out.E=E;""",
)
(p / "measured.m").write_text(s)
