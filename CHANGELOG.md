# 🐛 Bug Fixes and Changelog

## Version 1.2.1 - Critical Bug Fix (Latest - STABLE)

### Fixed: Persistent Index Out of Bounds Error ✅

**Issue:**
```
Simulation error: index 64939 is out of bounds for axis 0 with size 5000
```

**Root Cause:**
`create_adjacency_matrix()` was re-sampling data internally, causing dimension mismatches.

**Fix Applied:**
✅ Removed internal sampling from `create_adjacency_matrix()`  
✅ Added dimension assertion checks  
✅ Proper index management throughout GNN pipeline  

**Status:** ✅ **PRODUCTION READY**

---

## Version 1.2 - Enhanced Visualizations

✨ Added 4 new charts (6 total):
- Model Comparison
- Feature Importance  
- Transaction Network Graph
- Risk by Feature Categories

---

## Version 1.1 - Initial Bug Fixes

Partial fix for index error (completed in v1.2.1)

---

## Version 1.0 - Initial Release

✨ Hybrid ML fraud detection system

---

**Current Version:** 1.2.1 ✅ Stable
