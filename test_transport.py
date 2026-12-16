import desktop
import http.client
import threading

with desktop.ThreadingHTTPServer(("127.0.0.1",0),desktop.Desk) as server:
    server.recognize=lambda data: "amazing grace how sweet"
    threading.Thread(target=server.serve_forever,daemon=True).start()
    headers={"Host":desktop.HOST,"Origin":desktop.ORIGIN,
             "X-Session":desktop.KEY,"Content-Type":"application/octet-stream"}
    for change,size,code in [({},65536,200),({"Origin":"null"},65536,403),
                             ({"X-Session":"invalid"},65536,403),({},20,400),
                             ({"Host":"example.com"},65536,403)]:
        connection=http.client.HTTPConnection(*server.server_address)
        connection.request("POST","/listen",bytes(size),headers|change)
        response=connection.getresponse()
        assert response.status==code
        connection.close()
    server.shutdown()
    print("Desktop transport checks passed with simulated recognition")
