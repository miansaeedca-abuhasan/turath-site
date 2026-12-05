import ctypes,sys,os
L=ctypes.CDLL('libarchive.so.13')
L.archive_read_new.restype=ctypes.c_void_p
for f in ['archive_read_support_format_all','archive_read_support_filter_all']:getattr(L,f).argtypes=[ctypes.c_void_p]
L.archive_read_open_filename.argtypes=[ctypes.c_void_p,ctypes.c_char_p,ctypes.c_size_t]
L.archive_read_next_header.argtypes=[ctypes.c_void_p,ctypes.POINTER(ctypes.c_void_p)]
L.archive_entry_pathname.argtypes=[ctypes.c_void_p];L.archive_entry_pathname.restype=ctypes.c_char_p
L.archive_read_data.argtypes=[ctypes.c_void_p,ctypes.c_void_p,ctypes.c_size_t];L.archive_read_data.restype=ctypes.c_ssize_t
L.archive_read_free.argtypes=[ctypes.c_void_p]
def walk(path,want=None,out=None):
    a=L.archive_read_new();L.archive_read_support_format_all(a);L.archive_read_support_filter_all(a)
    if L.archive_read_open_filename(a,path.encode(),1<<20)!=0:return []
    names=[];e=ctypes.c_void_p()
    while L.archive_read_next_header(a,ctypes.byref(e))==0:
        n=L.archive_entry_pathname(e).decode('utf8','ignore');names.append(n)
        if want and want(n):
            buf=bytearray()
            b=ctypes.create_string_buffer(1<<20)
            while True:
                k=L.archive_read_data(a,b,1<<20)
                if k<=0:break
                buf+=b.raw[:k]
            open(os.path.join(out,os.path.basename(n)),'wb').write(buf)
    L.archive_read_free(a);return names
if __name__=='__main__':
    import glob
    D='/var/lib/claude-uploads/61bd0dcfba1234a2.disk/'
    os.makedirs('/tmp/epx',exist_ok=True);tot=0
    for f in sorted(glob.glob(D+'*.rar')):
        ns=walk(f,lambda n:n.lower().endswith('.epub'),'/tmp/epx')
        e=[n for n in ns if n.lower().endswith('.epub')];tot+=len(e)
        print(os.path.basename(f),len(ns),len(e),flush=True)
    print('epubs from rar',tot)
