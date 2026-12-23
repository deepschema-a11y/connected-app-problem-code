// InboundGuard.apex
// Marks cases whose text asks staff to authorize apps or share access.
public with sharing class InboundGuard {
    private static final Pattern ASK = Pattern.compile(
        '(?i)(authori[sz]e|approve|connect).{0,60}(app|application|code)');

    public static Boolean looksSuspicious(String text) {
        return String.isNotBlank(text) && ASK.matcher(text).find();
    }
}
