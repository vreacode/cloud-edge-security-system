const createStore = () => ({ events: {}, analyses: {}, alerts: {}, handling: [] });
function ingestCandidate(store, event) {
  if (!event.id || !event.streamId || !event.occurredAt || !event.ruleVersion) {
    throw new Error('候选缺少必要标识或版本');
  }
  const snapshot = JSON.stringify([event.id, event.streamId, event.occurredAt,
    event.ruleVersion, event.evidenceHash]);
  const previous = store.events[event.id];
  if (previous) {
    if (previous.snapshot !== snapshot) throw new Error('同一eventId内容冲突');
    return { duplicate: true, eventId: event.id };
  }
  store.events[event.id] = { ...event, snapshot };
  store.analyses[event.id] = {
    id: 'DEMO-A-' + event.id, eventId: event.id,
    status: event.evidenceReady ? 'queued' : 'awaiting_evidence'
  };
  return { duplicate: false, eventId: event.id };
}
function completeReview(store, eventId, result) {
  const event = store.events[eventId], analysis = store.analyses[eventId];
  if (!event || !analysis) throw new Error('候选不存在');
  if (!event.evidenceReady) throw new Error('证据未就绪，不能模拟复核完成');
  if (!['confirmed', 'rejected', 'indeterminate'].includes(result)) throw new Error('无效结论');
  if (analysis.status !== 'queued') throw new Error('已有终态；重新分析应创建新运行');
  analysis.status = result;
  if (result !== 'confirmed') return null;
  const key = event.id + ':' + event.ruleVersion;
  if (!store.alerts[key]) store.alerts[key] = {
    id: 'DEMO-AL-' + event.id, eventId, ruleVersion: event.ruleVersion,
    sourceAnalysisId: analysis.id, status: 'new', version: 1
  };
  return store.alerts[key];
}
function handleAlert(store, alertId, expectedVersion, action) {
  const alert = Object.values(store.alerts).find(a => a.id === alertId);
  if (!alert) throw new Error('告警不存在');
  if (alert.version !== expectedVersion) throw new Error('版本冲突，请刷新');
  if (!['acknowledge', 'resolve'].includes(action)) throw new Error('无效处置');
  if (action === 'acknowledge' && alert.status !== 'new') throw new Error('只能确认新告警');
  if (action === 'resolve' && alert.status !== 'acknowledged') throw new Error('请先确认');
  alert.status = action === 'resolve' ? 'closed' : 'acknowledged';
  alert.version++;
  store.handling.push({ alertId, action, actor: '原型演示账号', version: alert.version });
  return alert;
}
export {createStore, ingestCandidate, completeReview, handleAlert}
