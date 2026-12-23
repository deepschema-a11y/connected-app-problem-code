// ErpClient.apex
public with sharing class ErpClient {
    public static Integer pushOrder(Map<String, Object> order) {
        HttpRequest req = new HttpRequest();
        req.setEndpoint('callout:ERP_Orders/v1/orders');
        req.setMethod('POST');
        req.setHeader('Content-Type', 'application/json');
        req.setBody(JSON.serialize(order));
        req.setTimeout(20000);
        HttpResponse res = new Http().send(req);
        if (res.getStatusCode() >= 300) {
            System.debug(LoggingLevel.ERROR, 'ERP returned ' + res.getStatusCode());
        }
        return res.getStatusCode();
    }
}
