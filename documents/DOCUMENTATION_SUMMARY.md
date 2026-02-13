# Documents Summary - Bubu Care Web Version

## 技术栈变更

**2026-02-12**: 项目从 Python+Pygame 重构为 React+PixiJS

### 变更原因
- 原Python+Pygame技术栈无法满足布布IP形象还原度要求
- Web技术栈(PixiJS)更适合高精度2D渲染和换装系统

---

## 核心文档

### 1. 01_项目宪法文档.md
- **技术约束**: React 18 + Vite 5 + PixiJS 8
- **依赖控制**: ≤5个 (react, react-dom, pixi.js)
- **性能目标**: 60FPS, 内存<100MB, 首屏<3秒

### 2. 02 PRD V2.md
- **功能需求**: 保持不变 (宠物养成核心循环)
- **UI适配**: 响应式布局替代固定窗口
- **存储**: localStorage替代JSON文件

### 3. 03_技术方案文档.md
- **架构**: React组件 + PixiJS渲染 + Context状态管理
- **结构**: src/components/, src/game/, src/hooks/

### 4. 04_任务清单文档.md
- **阶段A**: 视觉/布局 (A1-A6)
- **阶段B**: 功能/逻辑 (B1-B7)
- **任务数**: 23个原子任务

---

## 文档结构

```
documents/
├── 01_项目宪法文档.md     # 核心法则和约束
├── 02 PRD V2.md          # 功能需求规格
├── 03_技术方案文档.md     # Web架构设计
├── 04_任务清单文档.md     # 前端开发任务列表
└── DOCUMENTATION_SUMMARY.md  # 本文档
```

---

## 一致性检查

| 检查项 | 状态 |
|--------|------|
| 技术栈版本一致 | ✅ |
| 存储方案一致 (localStorage) | ✅ |
| 性能指标一致 | ✅ |
| 任务清单覆盖PRD需求 | ✅ |

---

**最后更新**: 2026-02-12
**项目版本**: v2.0 (Web重构版)
