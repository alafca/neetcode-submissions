class Solution {
    /**
     * @param {string} s
     * @param {string} t
     * @return {boolean}
     */
    isAnagram(s, t) {
        const sorted_s = s.split('').sort();
        const sorted_t = t.split('').sort();
        return JSON.stringify(sorted_s) === JSON.stringify(sorted_t);
    }
}
