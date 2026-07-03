__author__ = 'klaus'
import scipy.sparse as sps
import pickle as pkl
import os as os

def mosarTime():
   initTm = 2000000000
   finTm = 0
   fList = os.listdir('./DATA/')
   for name in fList:
      fName = './DATA/' + name
      f = open(fName, 'rb')
      ln = f.readline()
      while ln != '':
         tm = int(ln.split('\t')[0])
         if tm > finTm:
            finTm = tm
         if tm < initTm:
            initTm = tm
         ln = f.readline()
      f.close()
   return initTm, finTm

def mosarNodes():
    fList = os.listdir('./DATA/')
    return len(fList)

def buildIndex():
    idx = dict()
    i = 0
    fList = os.listdir('./DATA/')
    for name in fList:
        idx[name.split('.')[0]] = i
        i = i+1
    return idx

def dimMatrix(nroNodes, tmIni, tmEnd):
    return nroNodes * (((tmEnd - tmIni) / 30) + 1)

def buildMatrix(nroNodes, index, start, end):
    dim = dimMatrix(nroNodes, start, end)
    Mk = sps.dok_matrix((dim,dim))
    m = 0
    fList = os.listdir('./DATA/')
    for name in fList:
	print name
        fName = './DATA/' + name
        f = open(fName, 'rb')
        ln = f.readline()
        while ln != '':
            tm = (int(ln.split('\t')[0]) - start) / 30
            orgNd = index[ln.split('\t')[1]]
            dstNd = index[ln.split('\t')[2]]
            nro = int(ln.split('\t')[3]) / 30
            while nro != 0:
                o = (nroNodes * tm) + orgNd
                d = (nroNodes * tm) + dstNd
                Mk[o,d] = 1
                nro = nro - 1
                tm = tm + 1
                m = m + 1
                if (m % 10000) == 0:
                    print m
	    ln = f.readline()
	f.close()
    print m
    return Mk.tocsr()

nroNodes = mosarNodes()
(start, end) = mosarTime()
dim = dimMatrix(nroNodes, start, end)

index = buildIndex()
f = open('nodeIndex.pck', 'wb')
pkl.dump(index, f)
f.close()
print 'Index written'

print dim
print index['PA-003-MEG']
print index['PA-048-BLH']

M = buildMatrix(nroNodes, index, start, end)

f = open('Matrix.pck', 'wb')
pkl.dump(M,f)
f.close()

print 'Done'
