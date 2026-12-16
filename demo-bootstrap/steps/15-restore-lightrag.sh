#!/usr/bin/env bash
# 步骤 1.5：恢复 LightRAG 数据（知识库 + 语料 + 配置 + 工具 + 启动脚本）。
#
# LightRAG 是外部派生检索层（非 git 仓库），数据必须整体迁移。
# 只提供 restore 策略：从 bundle 拷回（逐字节一致，演示可复现）。
# 无「regen」路径——知识库由 LLM ingest 产生，无法确定性重放。

set -euo pipefail
source "$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)/lib/common.sh"

BUNDLE_LR="${BUNDLE:-${BUNDLE_DIR}}/lightrag"

if [[ ! -d "${BUNDLE_LR}" ]]; then
  warn "bundle 中无 lightrag 数据（${BUNDLE_LR}），跳过 LightRAG 恢复"
  exit 0
fi

LR="${LIGHTRAG_ROOT}"
if [[ ! -d "${LR}" ]]; then
  warn "目标机无 lightrag 目录（${LR}），跳过（如需演示检索，请先整体迁移 lightrag 目录）"
  exit 0
fi

# restore_dir <bundle相对路径> <目标相对路径>
restore_dir() {
  local src="${BUNDLE_LR}/$1" dst="${LR}/$2"
  if [[ ! -e "${src}" ]]; then
    info "$(printf '%-40s %s' "$2" 'bundle 无此项，跳过')"
    return
  fi
  if [[ -e "${dst}" ]]; then
    warn "${dst} 已存在，备份为 ${dst}.bak"
    rm -rf "${dst}.bak"
    mv "${dst}" "${dst}.bak"
  fi
  mkdir -p "$(dirname "${dst}")"
  if command -v rsync >/dev/null 2>&1; then
    rsync -a --quiet "${src}/" "${dst}/"
  else
    cp -a "${src}" "${dst}"
  fi
  info "$(printf '%-40s %8s' "$2" "$(dir_bytes "${dst}")")"
}

step "restore: 恢复 LightRAG 数据"

# 1) 知识库（核心演示数据）
restore_dir rag_storage_bailian rag_storage_bailian
restore_dir rag_storage rag_storage

# 2) 语料（bundle 有则恢复；slim 导出时无）
restore_dir inputs inputs

# 3) 工具脚本 + 元数据
restore_dir tools tools
restore_dir meta meta

# 4) 配置 + 启动脚本（单文件，须与 rag_storage_bailian 平级）
for f in .env start.sh stop.sh readMe.md; do
  if [[ -f "${BUNDLE_LR}/${f}" ]]; then
    if [[ -e "${LR}/${f}" ]]; then
      cp -a "${LR}/${f}" "${LR}/${f}.bak"
    fi
    cp -a "${BUNDLE_LR}/${f}" "${LR}/${f}"
    info "$(printf '%-40s %8s' "${f}" "$(dir_bytes "${LR}/${f}")")"
  fi
done

# ---- 断言关键文件
if [[ -f "${LR}/.env" ]]; then
  info "LightRAG .env 就绪（LLM/存储/认证配置）"
else
  warn "缺 ${LR}/.env —— lightrag 启动会失败，请补全"
fi

if [[ -d "${LR}/rag_storage_bailian" ]]; then
  info "知识库就绪: ${LR}/rag_storage_bailian（$(count_files "${LR}/rag_storage_bailian") 文件，$(dir_bytes "${LR}/rag_storage_bailian")）"
fi

log ""
info "LightRAG 数据恢复完成。启动前须知："
info "  1) 重建 venv：cd ${LR} && python3 -m venv .venv && .venv/bin/pip install 'lightrag-hku[api]==1.5.7'"
info "  2) 设置密钥：echo 'export DASHSCOPE_API_KEY=sk-xxx' >> ~/.bashrc && source ~/.bashrc"
info "  3) 启动：cd ${LR} && ./start.sh   （冷启动约 6-10 分钟）"
