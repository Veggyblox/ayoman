import java.util.ArrayList;

public class MemberInfo {
    private String name;
    private int gradYear;
    private boolean hasGoodStanding;

    public MemberInfo(String name, int gradYear, boolean hasGoodStanding) {
        this.name = name;
        this.gradYear = gradYear;
        this.hasGoodStanding = hasGoodStanding;
    }

    public int getGradYear() {
        return gradYear;
    }

    public boolean inGoodStanding() {
        return hasGoodStanding;
    }
}

public class ClubMembers {
    private ArrayList<MemberInfo> memberList;

    public ClubMembers() {
        memberList = new ArrayList<MemberInfo>();
    }

    public void addMembers(String[] names, int gradYear) {
        for (String name : names) {
            memberList.add(new MemberInfo(name, gradYear, true));
        }
    }

    public ArrayList<MemberInfo> removeMembers(int year) {
        ArrayList<MemberInfo> removedGoodStanding = new ArrayList<MemberInfo>();

        for (int i = memberList.size() - 1; i >= 0; i--) {
            MemberInfo current = memberList.get(i);
            if (current.getGradYear() <= year) {
                if (current.inGoodStanding()) {
                    removedGoodStanding.add(current);
                }
                memberList.remove(i);
            }
        }

        return removedGoodStanding;
    }
}
