using namespace std;

class Solution {
public:
    int pivotInteger(int n) {
        int before = 1;
        int i = 1;
        int after = n * (n+1) / 2;

        while (before < after){
            after -= i;
            before += (i+1);
            i++;
        }     

        if (before == after){
            return i;
        } else {
            return -1;
        }

    }
};