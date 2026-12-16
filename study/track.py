from pathlib import Path

p = Path(__file__).parent
s = (
    (p / "measured.m")
    .read_text()
    .replace("function bundle=measured(", "function bundle=tracked(")
)


def edit(k, v):
    global s
    assert s.count(k) == 1, k
    s = s.replace(k, v)


edit(
    "vis=false(2,K);",
    "lastK=zeros(2,1);trip=zeros(2,1);trigger=false(2,1);lost=0;redirect=0;arrEmpty=0;vis=false(2,K);",
)
edit(" if t>=next-c.tol", " prior=belief;\n if t>=next-c.tol")
edit(
    "    belief(j,accepted)=",
    "    if strategies(j)=='I',accepted=[];end\n    belief(j,accepted)=",
)
edit("if strategies(i)=='S',continue;end", "if any(strategies(i)=='SI'),continue;end")
edit(" uvel=zeros(2,2);", " dest=zeros(2,1);\n uvel=zeros(2,2);")
edit(
    "  target(i,:)=w.p(k,:);",
    """  dest(i)=k;
  if lastK(i)~=k && any(prior(i,:)~=belief(i,:))
   old=available(prior(i,available)~=-1);
   pos=old(obs(i,old)==1 | prior(i,old)==1);
   if c.positivePriority && ~isempty(pos),old=pos;end
   oldK=0;
   if ~isempty(old)
    [~,h0]=min(sqrt(sum((w.p(old,:)-x(i,:)).^2,2)));oldK=old(h0);
   end
   trigger(i)=oldK~=k;redirect=redirect+trigger(i);
  elseif lastK(i)~=k
   trigger(i)=false;
  end
  target(i,:)=w.p(k,:);""",
)
edit(
    " if feed(1)>0 && feed(1)==feed(2)",
    """ trip(dest~=lastK)=0;trip=trip+dt*(dest>0);lastK=dest;
 if feed(1)>0 && feed(1)==feed(2)""",
)
edit(
    " assert(min(F)>-1e-6);",
    """ for i=1:2
  if trigger(i) && dest(i)>0 && arrival(i)<=dt+c.tol && F(dest(i))<=c.tol
   lost=lost+trip(i);arrEmpty=arrEmpty+1;
  end
 end
 assert(min(F)>-1e-6);""",
)
edit(
    "out.shared=shared;",
    "out.lost=lost;out.redirect=redirect;out.arrEmpty=arrEmpty;out.shared=shared;",
)
(p / "tracked.m").write_text(s)
