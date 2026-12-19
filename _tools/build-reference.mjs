import { execFileSync } from 'node:child_process'
import { copyFileSync, lstatSync, mkdirSync, readFileSync, writeFileSync } from 'node:fs'
import { basename, dirname, join, resolve } from 'node:path'
import { renderMermaidSVG } from 'beautiful-mermaid'
import MarkdownIt from 'markdown-it'

const [repo, destinationDir] = process.argv.slice(2)
const labels = { core: 'Core', action: 'Action', 'group-chat': 'Group Chat' }
if (!Object.hasOwn(labels, repo) || !destinationDir) {
  throw new Error('Run in a contract repository: build-reference.mjs <core|action|group-chat> <new directory>')
}
const label = labels[repo]
const git = (...args) => execFileSync('git', args, { encoding: 'utf8' }).trim()
const revision = git('rev-parse', 'HEAD')
const root = resolve(destinationDir)
mkdirSync(root)
mkdirSync(join(root, '_layouts'))
copyFileSync(join(import.meta.dirname, '../_layouts/protocol.html'), join(root, '_layouts/protocol.html'))
writeFileSync(join(root, '_config.yml'), `title: LOVE20 协议\nbaseurl: /${repo}\ndescription: LOVE20 ${label} 开发文档\n`)

const pages = new Map([
  ['README.md', ''],
  ['script/deploy/README.md', 'deploy/'],
  ['docs/specs/README.md', 'specs/'],
])
for (const file of git('ls-files', 'docs/specs').split('\n')) {
  if (/^docs\/specs\/\d{2}-[a-z0-9-]+\.md$/.test(file)) {
    pages.set(file, 'specs/' + basename(file, '.md') + '.html')
  }
}
if (repo === 'core') pages.set('docs/whitepaper-core.md', 'whitepaper-core.html')
if (repo === 'action') pages.set('docs/developing-an-action.md', 'developing-an-action.html')

function destination(href, env) {
  if (href.startsWith('#')) return href
  const url = new URL(href, 'https://source.invalid/' + env.source)
  if (url.origin !== 'https://source.invalid') return href
  const target = url.pathname.slice(1)
  const route = pages.get(target) ?? pages.get(target + 'README.md')
  if (route !== undefined) return '/' + repo + '/' + route + url.search + url.hash
  const kind = target.endsWith('/') ? 'tree' : 'blob'
  return `https://github.com/LOVE20BSC/${repo}/${kind}/${revision}/${target}${url.search}${url.hash}`
}

const markdown = new MarkdownIt({ html: false })
const rules = markdown.renderer.rules
rules.link_open = (tokens, index, options, env, renderer) => {
  const token = tokens[index]
  token.attrSet('href', destination(token.attrGet('href'), env))
  return renderer.renderToken(tokens, index, options)
}
rules.heading_open = (tokens, index, options, env, renderer) => {
  env.heading = tokens[index + 1].content
  const slug = env.heading.toLowerCase().replace(/[^\p{L}\p{N}_ -]/gu, '').replaceAll(' ', '-')
  let id = slug
  for (let count = 1; env.ids.has(id); count++) id = slug + '-' + count
  env.ids.add(id)
  tokens[index].attrSet('id', id)
  return renderer.renderToken(tokens, index, options)
}
const codeBlock = rules.fence
rules.fence = (tokens, index, options, env, renderer) => {
  const token = tokens[index]
  if (token.info.trim() !== 'mermaid') return codeBlock(tokens, index, options, env, renderer)
  const image = basename(env.output, '.html') + '-' + (++env.diagrams) + '.svg'
  const svg = renderMermaidSVG(token.content, {
    font: 'system-ui', bg: '#14191e', fg: '#eaecef', line: '#92999f', accent: '#fcd535', muted: '#cad5df',
  }).replace(/@import url\([^)]*\);/g, '')
  writeFileSync(join(dirname(env.output), image), svg)
  const alt = markdown.utils.escapeHtml(env.heading)
  return `<figure class="diagram"><a href="${image}"><img src="${image}" alt="${alt}">查看大图</a></figure>\n`
}

for (const [source, route] of pages) {
  if (!lstatSync(source).isFile()) throw new Error('Expected a regular file: ' + source)
  const output = join(root, route, !route || route.endsWith('/') ? 'index.html' : '')
  mkdirSync(dirname(output), { recursive: true })
  const body = readFileSync(source, 'utf8')
  const title = body.match(/^# (.+)$/m)?.[1].replaceAll('`', '')
  if (!title) throw new Error('Missing title: ' + source)
  const metadata = {
    layout: 'protocol', section: 'develop', title, repo, label,
    source: `https://github.com/LOVE20BSC/${repo}/blob/${revision}/${source}`,
  }
  const html = markdown.render(body, { source, output, ids: new Set(), diagrams: 0 })
  const frontMatter = Object.entries(metadata).map(([key, value]) => key + ': ' + JSON.stringify(value)).join('\n')
  writeFileSync(output, '---\n' + frontMatter + '\n---\n' + html.replace(/\{(?=[{%])/g, '&#123;'))
}
console.log('Built ' + pages.size + ' developer pages')
