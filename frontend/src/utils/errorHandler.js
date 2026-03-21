// 全局错误处理工具

// 处理 ResizeObserver 错误
export const handleResizeObserverError = () => {
  const originalError = window.onerror
  
  window.onerror = (message, source, lineno, colno, error) => {
    // 忽略 ResizeObserver 相关错误
    if (
      message === 'ResizeObserver loop completed with undelivered notifications.' ||
      (message && message.includes('ResizeObserver'))
    ) {
      return true // 阻止错误继续传播
    }
    
    // 其他错误正常处理
    if (originalError) {
      return originalError(message, source, lineno, colno, error)
    }
    
    return false
  }
  
  // 处理未捕获的 Promise 错误
  window.addEventListener('unhandledrejection', (event) => {
    if (
      event.reason && 
      event.reason.message && 
      event.reason.message.includes('ResizeObserver')
    ) {
      event.preventDefault()
      return
    }
  })
}

// Vue 错误处理器
export const createVueErrorHandler = () => {
  return (error, vm, info) => {
    // 忽略 ResizeObserver 相关错误
    if (
      error.message && 
      error.message.includes('ResizeObserver')
    ) {
      return
    }
    
    console.error('Vue Error:', error)
    console.error('Component:', vm)
    console.error('Info:', info)
    
    // 这里可以添加错误上报逻辑
    // reportError(error, vm, info)
  }
}

export default {
  handleResizeObserverError,
  createVueErrorHandler
}
