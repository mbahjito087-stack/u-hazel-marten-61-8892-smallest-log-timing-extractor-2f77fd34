import glob,re
r,=glob.glob("/input/*")
open("/output/"+r[7:-2]+"out","w").write(str(sum(map(int,re.findall("took=(\d+)ms",open(r).read())))))