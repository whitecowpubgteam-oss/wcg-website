# static server with gzip, like GitHub Pages
import http.server,gzip,sys,os
class H(http.server.SimpleHTTPRequestHandler):
    protocol_version='HTTP/1.1'
    def log_message(s,*a):pass
    def do_GET(s):
        f=s.translate_path(s.path)
        if os.path.isdir(f):f=os.path.join(f,'index.html')
        if not os.path.exists(f):s.send_response(404);s.send_header('Content-Length','0');s.end_headers();return
        b=open(f,'rb').read();s.send_response(200);s.send_header('Content-Type',s.guess_type(f))
        if f.endswith(('.html','.js','.css','.json','.svg','.webmanifest','.ics')):b=C.setdefault((f,os.path.getmtime(f)),gzip.compress(b,6));s.send_header('Content-Encoding','gzip')
        s.send_header('Content-Length',str(len(b)));s.send_header('Cache-Control','max-age=600');s.end_headers();s.wfile.write(b)
C={}
http.server.ThreadingHTTPServer(('',8765),H).serve_forever()
