class Solution {
public:
    int findPeakElement(vector<int>& nums) {
        int low=0,high=nums.size()-1;
        //nums[-1]=INT_MIN;
        //nums[nums.size()]=INT_MIN;
        while (low<=high){
            int mid=(low+high)>>1;
            bool left= (mid==0 ||  nums[mid]>nums[mid-1]);
            bool right= (mid==nums.size()-1 || nums[mid]>nums[mid+1]); 
            if (left && right){
                return mid;
            }
            else if( mid>0 && nums[mid]>nums[mid+1]){
                high =mid-1;
            }
            else{
                low=mid+1;
            }
        }
        return -1;
    }
};