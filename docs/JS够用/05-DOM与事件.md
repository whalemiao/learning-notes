# 第 05 课 · DOM 与事件

## 本课新词

| 词 | 读法 | 干什么 |
|---|---|---|
| `DOM` | 读"多姆" | 浏览器把 HTML 解析出的**一棵对象树** |
| `document` | 文档 | 整棵树的入口，所有查找都从它开始 |
| `querySelector` | 选择器查询 | 按 CSS 规则找元素（返回第一个） |
| `querySelectorAll` | — | 找全部（返回类数组） |
| `textContent` | 文本内容 | 改元素里的**文字** |
| `innerHTML` | 内部 HTML | 改元素里的 **HTML**（有风险） |
| `classList` | 类名列表 | 增删切换 class |
| `addEventListener` | 添加事件监听 | 给元素绑事件 |
| `e.target` | 事件的目标 | 被操作的那个元素 |
| `dataset` | 数据集 | 读 `data-*` 属性 |

## 一、DOM 是什么

浏览器读完 HTML，会把它变成一棵"对象树"：

```
document
└── <body>
    ├── <div id="side">
    │   └── <button id="btnPick">
    └── <canvas id="cv">
```

JS 通过操作这棵树来改页面——**不是改 HTML 文件，是改内存里的树**。

## 二、找元素

```js
const btn = document.getElementById("btnPick");      // 按 id（最快）
const box = document.querySelector("#side .group");   // 按 CSS 选择器（最通用）
const all = document.querySelectorAll("button");      // 全部
```

**`querySelector` 的写法和 CSS 一模一样**：

| 写法 | 找什么 |
|---|---|
| `#btnPick` | id 是 btnPick |
| `.toolbar` | class 含 toolbar |
| `button` | 所有 button 标签 |
| `#side button.on` | id=side 里 class 含 on 的 button |

**区别**：`querySelector` 只返回**第一个**；`querySelectorAll` 返回**全部**（类数组，可以用 `for...of` 遍历）。找不到时 `querySelector` 返回 `null`。

## 三、改内容 / 改样式

```js
const hud = document.getElementById("hud");

hud.textContent = "加载完成";          // 改文字（安全）
hud.innerHTML = "<b>加粗</b>";        // 改 HTML（能插标签，也有 XSS 风险）
```

**优先用 `textContent`**，除非你确实要插 HTML。

```js
hud.classList.add("on");              // 加 class
hud.classList.remove("on");           // 删 class
hud.classList.toggle("collapsed");    // 有就删、没有就加（最常用）
```

**优先改 class，不要直接写 `style`**——样式留在 CSS 里，JS 只切换状态。

## 四、事件：`addEventListener`

```js
const btn = document.getElementById("btnReset");

btn.addEventListener("click", () => {
  console.log("被点了");
});
```

**逐词**：

| 词 | 作用 |
|---|---|
| `addEventListener` | 挂一个监听器 |
| `"click"` | 事件名（字符串） |
| `() => {...}` | 事件发生时要执行的函数（回调） |

**回调里的 `event` 对象**：

```js
btn.addEventListener("click", (e) => {
  console.log(e.target);        // 被点的那个元素
  e.preventDefault();           // 阻止默认行为（比如链接跳转、表单提交）
});
```

常用事件：

| 事件 | 什么时候触发 |
|---|---|
| `click` | 点击 |
| `input` | 输入框内容变化（每次按键） |
| `change` | 值确定后（失焦、下拉选择） |
| `keydown` / `keyup` | 按键 |
| `pointerdown` / `pointermove` / `pointerup` | 指针（鼠标 + 触摸统一） |
| `wheel` | 滚轮 |

## 五、读输入框的值

```js
const input = document.querySelector("#brushSize");

input.addEventListener("input", (e) => {
  const v = Number(e.target.value);     // 拿到的是字符串，要转数字
  console.log(v);
});
```

**`<input>` 的 `.value` 永远是字符串**——和 Python 的 `input()` 一样，要算数先 `Number()`。

## 六、创建和插入元素

```js
const li = document.createElement("li");   // 造一个（还没进页面）
li.textContent = "新的一行";
li.className = "item";

document.querySelector("#list").appendChild(li);   // 插进去
```

删：`el.remove()`。

## 七、`data-*` 属性：给元素存数据

HTML 里：

```html
<div id="hud" data-probe="t=1.2" data-mask="shape:car"></div>
```

JS 里：

```js
hud.dataset.probe       // "t=1.2"
hud.dataset.mask        // "shape:car"
```

**`data-` 后面写什么，`dataset.` 后面就写什么**（短横线转驼峰：`data-my-key` → `dataset.myKey`）。

风洞里 `hud.dataset.probe = t` 就是在存调试信息——你在控制台输入 `document.getElementById('hud').dataset.probe` 就能读出来。

## 八、一次改一批时先"拼好再插"

如果往页面里插 500 个元素，一个个 append 会卡。标准做法：

```js
const html = items.map(x => `<li>${x}</li>`).join("");
document.querySelector("#list").innerHTML = html;
```

先拼成字符串，一次赋值。

## 九、速查

| 写法 | 作用 |
|---|---|
| `document.getElementById("x")` | 按 id 找 |
| `document.querySelector("css")` | 找第一个 |
| `document.querySelectorAll("css")` | 找全部 |
| `el.textContent = "..."` | 改文字 |
| `el.classList.toggle("on")` | 切 class |
| `el.addEventListener("click", fn)` | 绑事件 |
| `e.target.value` | 输入框的值 |
| `document.createElement("div")` | 造元素 |
| `el.appendChild(x)` | 插入 |
| `el.dataset.xxx` | 读 `data-xxx` |

## 十、三道练习

**练习 1**：给页面第一个按钮绑点击事件，点一下把它文字改成"点过了"。

<details><summary>参考答案</summary>

```js
const b = document.querySelector("button");
b.addEventListener("click", () => { b.textContent = "点过了"; });
```

</details>

**练习 2**：读 `#hud` 元素的 `data-probe` 属性。

<details><summary>参考答案</summary>

```js
console.log(document.getElementById("hud").dataset.probe);
```

</details>

**练习 3**：做一个"点一下切换深色"（给 `body` 加/删 class `dark`）。

<details><summary>参考答案</summary>

```js
document.querySelector("button").addEventListener("click", () => {
  document.body.classList.toggle("dark");
});
```

</details>

**下一课**：[06 异步](06-异步.md)
