// 信达通算法 · 演示数据池
// 所有视图共享，保证 PPT 截图各页口径一致

export const OURS = {
  shortName: '信达通算法',
  longName: '基于图嵌入的广义离策略强化学习算法',
  code: 'XDT-Algo',
  color: '#10b981'
}

// 算法目录（信达通 + 6 种公开基线算法）
export const algorithmCatalog = [
  {
    key: 'XDT',
    label: '信达通算法',
    kind: '图嵌入 · 离策略 RL',
    color: '#10b981',
    isOurs: true,
    desc: '基于图嵌入的广义离策略强化学习算法，针对 SOTA 非累加性目标重构策略梯度，结合双重方差缩减保证训练稳定。'
  },
  {
    key: 'LET',
    label: 'LET',
    kind: '最短期望路径',
    color: '#64748b',
    desc: '按边的期望旅行时间求最短路，忽略方差与拥堵风险，作为对照基线。'
  },
  {
    key: 'DOT',
    label: 'DOT',
    kind: '动态规划',
    color: '#f59e0b',
    desc: 'Decreasing Order of Time，基于 Bellman 递推估计准时概率，依赖完整分布模型。'
  },
  {
    key: 'OS-MIP',
    label: 'OS-MIP',
    kind: '混合整数规划',
    color: '#8b5cf6',
    desc: 'One-Step MIP 求解，建模为 MILP 调用商业求解器，单次决策耗时数秒到数十秒。'
  },
  {
    key: 'PQL',
    label: 'PQL',
    kind: 'On-policy RL',
    color: '#ec4899',
    desc: 'Practical Q-Learning，需预计算 K 条最短路，样本效率受限。'
  },
  {
    key: 'CTD',
    label: 'CTD',
    kind: 'On-policy RL',
    color: '#06b6d4',
    desc: 'Cascaded Temporal Difference，假设旅行时间高斯分布，泛化能力受限。'
  },
  {
    key: 'FMA',
    label: 'FMA',
    kind: '动态规划',
    color: '#ef4444',
    desc: 'Fourth Moment Approach，基于矩近似，计算复杂度高。'
  }
]

export const algorithmByKey = algorithmCatalog.reduce((acc, item) => {
  acc[item.key] = item
  return acc
}, {})

// 痛点 → 信达通解法 对照（来自官方简介的三点痛点）
export const painPoints = [
  {
    index: '01',
    issue: '计算效率低',
    cause: '传统 DP / MILP 类算法依赖卷积积分或商业求解器，单次决策耗时数秒到数十秒，无法满足实时导航。',
    solve: '广义策略梯度 + 神经网络近似',
    result: '亚秒级决策（< 50 ms）',
    metric: '−180×'
  },
  {
    index: '02',
    issue: '训练不稳定',
    cause: '稀疏二值奖励 + 重要性采样比方差大，传统离策略 RL 难以收敛，常出现训练发散与策略坍缩。',
    solve: '加权重要性采样 + 控制变量（双重方差缩减）',
    result: '训练曲线单调收敛',
    metric: '稳定收敛'
  },
  {
    index: '03',
    issue: '泛化能力弱',
    cause: '传统 RL 多为 all-to-one 解法，更换 OD 对需要重新训练，无法迁移到未见过的起讫点。',
    solve: '32 维节点图嵌入 + 端到端联合训练',
    result: '全网零样本泛化',
    metric: '0 重训'
  }
]

// 四维能力对照表
export const capabilityMatrix = {
  columns: [
    { key: 'distFree', label: '无分布假设' },
    { key: 'sampleEff', label: '样本高效' },
    { key: 'zeroShot', label: '零样本泛化' },
    { key: 'realTime', label: '实时决策' }
  ],
  rows: [
    { algo: 'XDT',    distFree: true,  sampleEff: true,  zeroShot: true,  realTime: true  },
    { algo: 'LET',    distFree: true,  sampleEff: '—',   zeroShot: true,  realTime: true  },
    { algo: 'DOT',    distFree: false, sampleEff: '—',   zeroShot: false, realTime: false },
    { algo: 'OS-MIP', distFree: true,  sampleEff: '—',   zeroShot: false, realTime: false },
    { algo: 'PQL',    distFree: true,  sampleEff: false, zeroShot: false, realTime: true  },
    { algo: 'CTD',    distFree: false, sampleEff: false, zeroShot: false, realTime: true  },
    { algo: 'FMA',    distFree: false, sampleEff: '—',   zeroShot: false, realTime: false }
  ]
}

// 主成绩 ── 成都主城高峰，T = 1.0 × tLET
export const sotaScore = [
  { algo: 'XDT',    prob: 0.78 },
  { algo: 'CTD',    prob: 0.71 },
  { algo: 'DOT',    prob: 0.69 },
  { algo: 'OS-MIP', prob: 0.66 },
  { algo: 'PQL',    prob: 0.63 },
  { algo: 'FMA',    prob: 0.58 },
  { algo: 'LET',    prob: 0.52 }
]

// 决策耗时（log 尺度，ms）
export const decisionTimeMs = [
  { algo: 'XDT',    ms: 45 },
  { algo: 'LET',    ms: 12 },
  { algo: 'PQL',    ms: 62 },
  { algo: 'CTD',    ms: 88 },
  { algo: 'FMA',    ms: 5400 },
  { algo: 'DOT',    ms: 8300 },
  { algo: 'OS-MIP', ms: 12000 }
]

// 训练曲线（横轴 episode 数 ×100）
export const trainingCurve = [
  { ep: 0,   xdt: 0.18, ctd: 0.18, pql: 0.18 },
  { ep: 50,  xdt: 0.42, ctd: 0.31, pql: 0.27 },
  { ep: 100, xdt: 0.56, ctd: 0.40, pql: 0.34 },
  { ep: 200, xdt: 0.66, ctd: 0.51, pql: 0.41 },
  { ep: 400, xdt: 0.73, ctd: 0.58, pql: 0.49 },
  { ep: 600, xdt: 0.76, ctd: 0.61, pql: 0.53 },
  { ep: 800, xdt: 0.78, ctd: 0.63, pql: 0.55 }
]

// 消融实验
export const ablation = [
  { variant: '基础策略梯度',                prob: 0.61 },
  { variant: '+ 扩展价值函数',              prob: 0.66 },
  { variant: '+ 离策略采样',                prob: 0.69 },
  { variant: '+ 加权重要性采样',            prob: 0.74 },
  { variant: '+ 控制变量 (完整信达通算法)', prob: 0.78 }
]

// 城市 × 时段矩阵
export const scenarioMatrix = [
  { city: '成都', period: '工作日高峰',   xdt: 0.78, let: 0.52 },
  { city: '成都', period: '工作日非高峰', xdt: 0.91, let: 0.88 },
  { city: '成都', period: '周末高峰',     xdt: 0.81, let: 0.61 },
  { city: '北京', period: '工作日高峰',   xdt: 0.74, let: 0.49 },
  { city: '北京', period: '工作日非高峰', xdt: 0.89, let: 0.86 },
  { city: '北京', period: '周末高峰',     xdt: 0.77, let: 0.58 }
]

// 训练 / 部署元信息
export const runtimeStats = {
  trainEpisodes: 80000,
  trainOdPairs: 100,
  testOdPairs: 50,
  embedDim: 32,
  bufferSize: 100,
  learningRate: 0.001,
  trainHardware: 'AMD Ryzen 5 3600 · 16GB RAM',
  cityNetworks: [
    '成都主城 (1052 N · 2836 E)',
    '北京主城 (933 N · 2950 E)',
    'Anaheim (416 N · 914 E)',
    'Sioux Falls (24 N · 76 E)'
  ]
}

// 训练 OD 集（用于 Admin "用户管理" 页改造后的训练 OD 列表）
export const trainingOdSet = [
  { id: 'OD-001', origin: '#128', destination: '#423', budgetMin: 24, sotaProb: 0.81, status: 'Trained' },
  { id: 'OD-002', origin: '#205', destination: '#612', budgetMin: 18, sotaProb: 0.76, status: 'Trained' },
  { id: 'OD-003', origin: '#089', destination: '#341', budgetMin: 32, sotaProb: 0.84, status: 'Trained' },
  { id: 'OD-004', origin: '#456', destination: '#788', budgetMin: 21, sotaProb: 0.72, status: 'Trained' },
  { id: 'OD-005', origin: '#312', destination: '#915', budgetMin: 28, sotaProb: 0.79, status: 'Held-out' },
  { id: 'OD-006', origin: '#677', destination: '#244', budgetMin: 15, sotaProb: 0.69, status: 'Held-out' },
  { id: 'OD-007', origin: '#102', destination: '#558', budgetMin: 36, sotaProb: 0.86, status: 'Trained' },
  { id: 'OD-008', origin: '#831', destination: '#076', budgetMin: 19, sotaProb: 0.74, status: 'Trained' },
  { id: 'OD-009', origin: '#395', destination: '#722', budgetMin: 26, sotaProb: 0.77, status: 'Held-out' },
  { id: 'OD-010', origin: '#588', destination: '#163', budgetMin: 22, sotaProb: 0.41, status: 'Failed' },
  { id: 'OD-011', origin: '#241', destination: '#869', budgetMin: 30, sotaProb: 0.82, status: 'Trained' },
  { id: 'OD-012', origin: '#714', destination: '#502', budgetMin: 17, sotaProb: 0.71, status: 'Trained' }
]

// Navigation 三条候选路线（含坐标 + 算法标签 + SOTA 概率）
export const candidateRoutes = [
  {
    key: 'clockwiseBridge',
    algo: 'XDT',
    sotaProb: 0.78,
    etaMin: 17,
    distanceKm: 3.4,
    decisionMs: 45,
    label: '顺时针过桥路线',
    short: '顺时针过桥',
    reason: '信达通算法在剩余预算 17 min 时倾向选择此路径，平衡均值与方差',
    detail: '从西侧入口出发后沿校内道路向南绕行，在白石桥位置过河，再接入图书馆方向，不直接跨越江安河。',
    coordinates: [
      [103.9896, 30.5607],
      [103.9901, 30.5596],
      [103.9916, 30.5585],
      [103.9937, 30.5577],
      [103.9960, 30.5574],
      [103.9982, 30.5577],
      [103.9998, 30.5585],
      [104.0008, 30.5596],
      [104.0022, 30.5598],
      [104.0037, 30.5595]
    ]
  },
  {
    key: 'clockwiseRiver',
    algo: 'CTD',
    sotaProb: 0.71,
    etaMin: 18,
    distanceKm: 3.7,
    decisionMs: 88,
    label: '顺时针沿河路线',
    short: '顺时针沿河',
    reason: 'CTD 假设高斯旅行时间分布，倾向沿河北岸主干道',
    detail: '贴着不高山上方与江安河北侧道路行进，经过桥位后转入东侧道路，绕行更自然，展示沿河道路规划效果。',
    coordinates: [
      [103.9896, 30.5607],
      [103.9908, 30.5614],
      [103.9925, 30.5619],
      [103.9946, 30.5624],
      [103.9968, 30.5627],
      [103.9990, 30.5625],
      [104.0005, 30.5616],
      [104.0014, 30.5605],
      [104.0037, 30.5595]
    ]
  },
  {
    key: 'counterclockwise',
    algo: 'LET',
    sotaProb: 0.52,
    etaMin: 20,
    distanceKm: 4.0,
    decisionMs: 12,
    label: '逆时针 LET 基线',
    short: '逆时针基线',
    reason: 'LET 仅按期望时间最短选择，不考虑方差与拥堵风险',
    detail: '从西侧入口向外圈绕行，再从东侧道路接近终点；路线更长，但通行冲突更少。',
    coordinates: [
      [103.9896, 30.5607],
      [103.9891, 30.5599],
      [103.9888, 30.5594],
      [103.9890, 30.5586],
      [103.9896, 30.5576],
      [103.9907, 30.5569],
      [103.9920, 30.5565],
      [103.9937, 30.5563],
      [103.9954, 30.5562],
      [103.9973, 30.5564],
      [103.9989, 30.5568],
      [104.0005, 30.5572],
      [104.0018, 30.5579],
      [104.0028, 30.5587],
      [104.0037, 30.5595]
    ]
  }
]

// 默认拥堵 / 慢速点
export const defaultTrafficPoints = {
  danger: [104.0018, 30.5579],
  warning: [103.9968, 30.5627]
}
