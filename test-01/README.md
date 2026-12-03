# 打磚塊

## 網頁版井字遊戲

用瀏覽器開啟 `index.html` 即可遊玩，可選擇雙人對戰或挑戰電腦。

## 開始遊戲

在 Windows 上雙擊「啟動打磚塊.bat」。第一次執行時，批次檔會自動安裝 pygame。

也可以在終端機執行：

```bash
python -m pip install -r requirements.txt
python main.py
```

## 操作方式

- `←` / `→` 或 `A` / `D`：移動擋板
- `空白鍵` / `Enter`：開始、繼續或重新開始
- `P`：暫停
- `Esc`：離開

清除磚塊可以得分並進入下一關；每關速度會提高，部分後續關卡的磚塊需要撞兩次才會消失。
