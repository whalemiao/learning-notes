# 第 05 课 · DOM 与事件

## 一、DOM 就是"页面上的一棵树"

浏览器把你写的 HTML 解析成一棵对象树，JS 通过操作这棵树来改页面。

```js
// 找元素
const btn  = document.getElementById("btnPick");       // 按 id
const box  = document.querySelector("#side .group");    // 按 CSS 选择器
const all  = document.querySelectorAll("button");       // 全部（类数组）
```

`querySelector` 的写法和 CSS 一模一样：

| 写法 | 找什么 |
|---|---|
| `#btnPick` | id 是 btnPick |
| `.toolbar` | class 包含 toolbar |
| `button` | 所有 button 标签 |
| `#side button.on` | id=side 里 class 含 on 的 button |

## 二、改内容 / 改样式

```js
const hud = document.getElementById("hud");

hud.textContent = "加载完成";          // 改文字（最安全）
hud.innerHTML = "<b>加粗</b>";        // 改 HTML（有 XSS 风险，慎用）

hud.style.color = "red";              // 改单个样式
hud.classList.add("on");              // 加 class
hud.classList.remove("on");           // 删 class
hud.classList.toggle("collapsed");    // 有就删、没有就加（最常用）
```

**优先改 class，不要直接写 style**——样式留在 CSS 里，JS 只切换状态。

## 三、事件：`addEventListener`

```js
const btn = document.getElementById("btnReset");

btn.addEventListener("click", () => {
  console.log("被点了");
});
```

**回调里的 `event` 对象**：

```js
btn.addEventListener("click", (e) => {
  console.log(e.target);        // 被点的元素
  e.preventDefault();           // 阻止默认行为（比如链接跳转）
});
```

常用事件：

| 事件 | 什么时候触发 |
|---|---|
| `click` | 点击 |
| `input` | 输入框内容变化（每次按键） |
| `change` | 值确定后（失焦、下拉选择） |
| `keydown` / `keyup` | 按键 |
| `pointerdown` / `pointermove` / `pointerup` | 鼠标/触摸统一（项目里用的这套） |
| `wheel` | 滚轮 |

## 四、读输入框的值

```js
const input = document.querySelector("#brushSize");

input.addEventListener("input", (e) => {
  const v = Number(e.target.value);     // 拿到的是字符串，要转数字
  console.log(v);
});
```

**`<input>` 的 `.value` 永远是字符串**——和 Python 的 `input()` 一样。

## 五、创建和插入元素

```js
const li = document.createElement("li");
li.textContent = "新的一行";
li.className = "item";

document.querySelector("#list").appendChild(li);
```

删：`el.remove()`。

## 六、`data-*` 属性：给元素存数据

```html
<div id="hud" data-probe="t=1.2" data-mask="shape:car"></div>
```

```js
hud.dataset.probe       // "t=1.2"
hud.dataset.mask        // "shape:car"
```

项目里 `hud.dataset.probe = t` 就是在存调试信息——你在控制台输入 `document.getElementById('hud').dataset.probe` 就能读出来。

## 七、一次改一批时先"摘下来"

如果往页面里插 500 个元素，一个个 append 会卡。标准做法是先拼好，一次性插入：

```js
const html = items.map(x => `<li>${x}</li>`).join("");
document.querySelector("#list").innerHTML = html;
```

## 八、速查

| 写法 | 作用 |
|---|---|
| `document.getElementById("x")` | 按 id 找 |
| `document.querySelector("css")` | 按选择器找第一个 |
| `document.querySelectorAll("css")` | 全部 |
| `el.textContent = "..."` | 改文字 |
| `el.classList.toggle("on")` | 切 class |
| `el.addEventListener("click", fn)` | 绑事件 |
| `e.target.value` | 输入框的值 |
| `document.createElement("div")` | 造元素 |
| `el.appendChild(x)` | 插入 |
| `el.dataset.xxx` | 读 `data-xxx` |

## 九、三道练习

**练习 1**：给页面上的第一个按钮绑点击事件，点一下把它的文字改成"点过了"。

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

**练习 3**：做一个"点一下切换深色"的功能（给 `body` 加/删 class `dark`）。

<details><summary>参考答案</summary>

```js
document.querySelector("button").addEventListener("click", () => {
  document.body.classList.toggle("dark");
});
```

</details>

**下一课**：[06 异步](06-异步.md)
