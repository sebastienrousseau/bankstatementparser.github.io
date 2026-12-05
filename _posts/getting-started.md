---
name: "Bank Statement Parser"
short_name: "bankstatementparser"
title: "Getting Started: Install CLI & Native Python/Rust SDK"
description: "Step-by-step installation instructions for Bank Statement Parser via Cargo, Pip, Homebrew, and Docker with immediate CLI execution and Python code examples."
keywords: "install bank statement parser, cargo bankstatementparser, pip bankstatementparser, CLI bank statement parser"
author: "Sebastien Rousseau"
date: "2026-09-01"
language: "en-GB"
layout: "page"
permalink: "https://bankstatementparser.com/getting-started/"
logo: "https://cloudcdn.pro/bankstatementparser/v1/logos/bankstatementparser.svg"
banner: "https://cloudcdn.pro/stocks/images/quantum-computer-room-1200.webp"
banner_alt: "Bank Statement Parser — High-Throughput Financial Document Parsing Engine"
eyebrow: "Installation & Guide"
headline: "Getting Started with Bank Statement Parser"
lead: "Installation instructions for Rust, Python, Docker, and CLI alongside step-by-step extraction quickstarts."
---

Bank Statement Parser is an open-source, high-throughput financial document engine engineered in Rust with native Python bindings. Follow this guide to install the binary, process multi-format statement documents, or embed the SDK directly into your application stack.

<div class="install-grid">
<div class="install-card">
<div class="install-card-header">
<h2 class="install-card-title">Rust (Cargo)</h2>
<span class="install-card-tag">Crate v0.0.28</span>
</div>
<p class="install-card-desc">Native library integration and standalone CLI compiled directly from source for maximum CPU throughput.</p>
<pre><code>cargo install bankstatementparser</code></pre>
</div>

<div class="install-card">
<div class="install-card-header">
<h2 class="install-card-title">Python (Pip)</h2>
<span class="install-card-tag">PyPI v0.0.28</span>
</div>
<p class="install-card-desc">Pre-compiled PyO3 binary wheels for Linux, macOS (Apple Silicon and Intel), and Windows with optional Parquet extras.</p>
<pre><code>pip install bankstatementparser
# Optional: Apache Parquet and Polars streaming support
pip install "bankstatementparser[parquet]"
pip install "bankstatementparser[polars]"</code></pre>
</div>

<div class="install-card">
<div class="install-card-header">
<h2 class="install-card-title">Docker Engine</h2>
<span class="install-card-tag">OCI Container</span>
</div>
<p class="install-card-desc">Minimal, non-root container image published on GitHub Container Registry for air-gapped CI/CD execution.</p>
<pre><code>docker pull ghcr.io/sebastienrousseau/bankstatementparser:latest</code></pre>
</div>

<div class="install-card">
<div class="install-card-header">
<h2 class="install-card-title">Homebrew Tap</h2>
<span class="install-card-tag">macOS &amp; Linux</span>
</div>
<p class="install-card-desc">Pre-built standalone CLI binary distributed via official Homebrew tap for immediate terminal workstation access.</p>
<pre><code>brew install sebastienrousseau/tap/bankstatementparser</code></pre>
</div>
</div>

<div class="step-item">
<div class="step-header">
<span class="step-badge">01</span>
<h2 class="step-title">Command Line Interface (CLI) Extraction</h2>
</div>
<p>The standalone binary provides fast parsing for individual bank statement files across digital PDF, CSV, OFX, and QIF formats, emitting standard JSON, CSV, or ISO 20022 CAMT.053 XML:</p>

<div class="terminal-box my-3">
<div class="terminal-bar">
<span class="terminal-dot dot-red"></span>
<span class="terminal-dot dot-yellow"></span>
<span class="terminal-dot dot-green"></span>
<span class="terminal-title">bash — cli quickstart</span>
</div>
<div class="terminal-body" tabindex="0">
<div class="t-line"><span class="t-comment">&#35; Extract statement PDF to standard JSON</span></div>
<div class="t-line"><span class="t-prompt">$</span>bankstatementparser --input statement.pdf --output statement.json</div>
<div class="t-line">&nbsp;</div>
<div class="t-line"><span class="t-comment">&#35; Convert OFX banking file to CSV</span></div>
<div class="t-line"><span class="t-prompt">$</span>bankstatementparser --input statement.ofx --output statement.csv --format csv</div>
<div class="t-line">&nbsp;</div>
<div class="t-line"><span class="t-comment">&#35; Transform PDF statement into ISO 20022 CAMT.053 XML</span></div>
<div class="t-line"><span class="t-prompt">$</span>bankstatementparser --input statement.pdf --output statement.xml --format camt053</div>
</div>
</div>

<p>For high-volume transaction processing, enable multi-threaded batch ingestion to parse entire directories in parallel:</p>

<div class="terminal-box my-3">
<div class="terminal-bar">
<span class="terminal-dot dot-red"></span>
<span class="terminal-dot dot-yellow"></span>
<span class="terminal-dot dot-green"></span>
<span class="terminal-title">bash — batch processing</span>
</div>
<div class="terminal-body" tabindex="0">
<div class="t-line"><span class="t-comment">&#35; Process all statements in a directory using 8 parallel worker threads</span></div>
<div class="t-line"><span class="t-prompt">$</span>bankstatementparser --batch-dir ./statements/ --output-dir ./extracted_json/ --threads 8</div>
</div>
</div>
</div>

<div class="step-item">
<div class="step-header">
<span class="step-badge">02</span>
<h2 class="step-title">Rust Library Integration</h2>
</div>
<p>Add the dependency to your <code>Cargo.toml</code>:</p>

<div class="terminal-box my-3">
<div class="terminal-bar">
<span class="terminal-dot dot-red"></span>
<span class="terminal-dot dot-yellow"></span>
<span class="terminal-dot dot-green"></span>
<span class="terminal-title">Cargo.toml</span>
</div>
<div class="terminal-body" tabindex="0">
<div class="t-line"><span class="t-key">[dependencies]</span></div>
<div class="t-line">bankstatementparser = <span class="t-val">&quot;0.0.28&quot;</span></div>
</div>
</div>

<p>Parse any statement into strongly-typed transaction structs with compile-time memory safety:</p>

<div class="terminal-box my-3">
<div class="terminal-bar">
<span class="terminal-dot dot-red"></span>
<span class="terminal-dot dot-yellow"></span>
<span class="terminal-dot dot-green"></span>
<span class="terminal-title">main.rs</span>
</div>
<div class="terminal-body" tabindex="0">
<div class="t-line"><span class="t-key">use</span> bankstatementparser::{Parser, StatementFormat};</div>
<div class="t-line"><span class="t-key">use</span> std::path::Path;</div>
<div class="t-line">&nbsp;</div>
<div class="t-line"><span class="t-key">fn</span> <span class="t-val">main</span>() -&gt; Result&lt;(), Box&lt;<span class="t-key">dyn</span> std::error::Error&gt;&gt; {</div>
<div class="t-line">&nbsp;&nbsp;&nbsp;&nbsp;<span class="t-key">let</span> parser = Parser::new();</div>
<div class="t-line">&nbsp;&nbsp;&nbsp;&nbsp;<span class="t-key">let</span> statement = parser.parse_file(Path::new(<span class="t-val">&quot;statement.pdf&quot;</span>))?;</div>
<div class="t-line">&nbsp;</div>
<div class="t-line">&nbsp;&nbsp;&nbsp;&nbsp;println!(<span class="t-val">&quot;Account: {}&quot;</span>, statement.account_id);</div>
<div class="t-line">&nbsp;&nbsp;&nbsp;&nbsp;println!(<span class="t-val">&quot;Balance: {} {}&quot;</span>, statement.closing_balance, statement.currency);</div>
<div class="t-line">&nbsp;</div>
<div class="t-line">&nbsp;&nbsp;&nbsp;&nbsp;<span class="t-key">for</span> tx <span class="t-key">in</span> statement.transactions {</div>
<div class="t-line">&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;println!(<span class="t-val">&quot;{} | {} | {}&quot;</span>, tx.date, tx.amount, tx.description);</div>
<div class="t-line">&nbsp;&nbsp;&nbsp;&nbsp;}</div>
<div class="t-line">&nbsp;</div>
<div class="t-line">&nbsp;&nbsp;&nbsp;&nbsp;Ok(())</div>
<div class="t-line">}</div>
</div>
</div>
</div>

<div class="step-item">
<div class="step-header">
<span class="step-badge">03</span>
<h2 class="step-title">Python SDK Integration</h2>
</div>
<p>Extract and validate transaction records within your Python data science and finance workflows with zero native compilation:</p>

<div class="terminal-box my-3">
<div class="terminal-bar">
<span class="terminal-dot dot-red"></span>
<span class="terminal-dot dot-yellow"></span>
<span class="terminal-dot dot-green"></span>
<span class="terminal-title">python — main.py</span>
</div>
<div class="terminal-body" tabindex="0">
<div class="t-line"><span class="t-key">from</span> bankstatementparser <span class="t-key">import</span> (</div>
<div class="t-line">&nbsp;&nbsp;&nbsp;&nbsp;BankStatementParser, CamtParser, Bai2Parser, ParquetStreamWriter,</div>
<div class="t-line">)</div>
<div class="t-line">&nbsp;</div>
<div class="t-line"><span class="t-comment">&#35; 1. Parse statement into strongly-typed Transaction models</span></div>
<div class="t-line">parser = BankStatementParser()</div>
<div class="t-line">statement = parser.parse_file(<span class="t-val">&quot;statement.pdf&quot;</span>)</div>
<div class="t-line">&nbsp;</div>
<div class="t-line"><span class="t-comment">&#35; 2. Stream transactions directly to Apache Parquet</span></div>
<div class="t-line"><span class="t-key">with</span> ParquetStreamWriter(<span class="t-val">&quot;transactions.parquet&quot;</span>) <span class="t-key">as</span> writer:</div>
<div class="t-line">&nbsp;&nbsp;&nbsp;&nbsp;writer.write_batch(statement.transactions)</div>
<div class="t-line">&nbsp;</div>
<div class="t-line">print(<span class="t-val">f&quot;Extracted {len(statement.transactions)} transactions into Parquet.&quot;</span>)</div>
</div>
</div>
</div>

<div class="step-item">
<div class="step-header">
<span class="step-badge">04</span>
<h2 class="step-title">Zero-Telemetry Execution Guarantees</h2>
</div>
<p>Every extraction pipeline executes exclusively within local process memory. Bank Statement Parser makes zero outbound network calls, transmits no analytical telemetry, and requires no external SaaS API keys:</p>

<div class="doc-visual-card">
<picture>
<source media="(max-width: 40rem)" srcset="https://cloudcdn.pro/stocks/images/quantum-computer-room-320.webp 320w, https://cloudcdn.pro/stocks/images/quantum-computer-room-640.webp 640w, https://cloudcdn.pro/stocks/images/quantum-computer-room-1200.webp 1200w" sizes="100vw">
<img src="https://cloudcdn.pro/stocks/images/quantum-computer-room-1200.webp" alt="High-throughput financial document engineering architecture" width="1200" height="675" loading="lazy" />
</picture>
<div class="doc-visual-caption">Air-gapped execution architecture: banking statements are tokenized and validated entirely within local memory with zero external telemetry.</div>
</div>
</div>
