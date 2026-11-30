<p align="center">
  <img src="docs/assets/lunatap-logo.svg" width="112" alt="Lunatap logo">
</p>

<h1 align="center">Lunatap</h1>

<p align="center">
  <b>Let your AI agent test your iOS app.</b><br>
  Your coding agent builds the app, taps through it on a simulator or an iPhone,<br>
  checks every screen, and brings back the logs and network calls as evidence.
</p>

<p align="center">
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-Apache%202.0-blue" alt="License: Apache 2.0"></a>
  <img src="https://img.shields.io/badge/macOS-Xcode%2015%2B-147EFB?logo=xcode&logoColor=white" alt="macOS with Xcode 15+">
  <img src="https://img.shields.io/badge/iOS-simulator%20%7C%20iPhone-black?logo=apple" alt="iOS simulator and iPhone">
  <img src="https://img.shields.io/badge/MCP-server-8A63D2" alt="MCP server">
  <img src="https://img.shields.io/badge/python-3.12%2B-3776AB?logo=python&logoColor=white" alt="Python 3.12+">
</p>

<p align="center"><sub>WORKS WITH</sub></p>
<p align="center">
  <img src="https://img.shields.io/badge/Claude%20Code-D97757?style=for-the-badge&logo=claude&logoColor=white" alt="Claude Code">
  <img src="https://img.shields.io/badge/Cursor-000000?style=for-the-badge&logo=cursor&logoColor=white" alt="Cursor">
  <img src="https://img.shields.io/badge/Codex-10A37F?style=for-the-badge&logo=data%3Aimage%2Fsvg%2Bxml%3Bbase64%2CPHN2ZyByb2xlPSJpbWciIHZpZXdCb3g9IjAgMCAyNCAyNCIgeG1sbnM9Imh0dHA6Ly93d3cudzMub3JnLzIwMDAvc3ZnIj48dGl0bGU%2BT3BlbkFJPC90aXRsZT48cGF0aCBmaWxsPSIjZmZmZmZmIiBkPSJNMjIuMjgxOSA5LjgyMTFhNS45ODQ3IDUuOTg0NyAwIDAgMC0uNTE1Ny00LjkxMDggNi4wNDYyIDYuMDQ2MiAwIDAgMC02LjUwOTgtMi45QTYuMDY1MSA2LjA2NTEgMCAwIDAgNC45ODA3IDQuMTgxOGE1Ljk4NDcgNS45ODQ3IDAgMCAwLTMuOTk3NyAyLjkgNi4wNDYyIDYuMDQ2MiAwIDAgMCAuNzQyNyA3LjA5NjYgNS45OCA1Ljk4IDAgMCAwIC41MTEgNC45MTA3IDYuMDUxIDYuMDUxIDAgMCAwIDYuNTE0NiAyLjkwMDFBNS45ODQ3IDUuOTg0NyAwIDAgMCAxMy4yNTk5IDI0YTYuMDU1NyA2LjA1NTcgMCAwIDAgNS43NzE4LTQuMjA1OCA1Ljk4OTQgNS45ODk0IDAgMCAwIDMuOTk3Ny0yLjkwMDEgNi4wNTU3IDYuMDU1NyAwIDAgMC0uNzQ3NS03LjA3Mjl6bS05LjAyMiAxMi42MDgxYTQuNDc1NSA0LjQ3NTUgMCAwIDEtMi44NzY0LTEuMDQwOGwuMTQxOS0uMDgwNCA0Ljc3ODMtMi43NTgyYS43OTQ4Ljc5NDggMCAwIDAgLjM5MjctLjY4MTN2LTYuNzM2OWwyLjAyIDEuMTY4NmEuMDcxLjA3MSAwIDAgMSAuMDM4LjA1MnY1LjU4MjZhNC41MDQgNC41MDQgMCAwIDEtNC40OTQ1IDQuNDk0NHptLTkuNjYwNy00LjEyNTRhNC40NzA4IDQuNDcwOCAwIDAgMS0uNTM0Ni0zLjAxMzdsLjE0Mi4wODUyIDQuNzgzIDIuNzU4MmEuNzcxMi43NzEyIDAgMCAwIC43ODA2IDBsNS44NDI4LTMuMzY4NXYyLjMzMjRhLjA4MDQuMDgwNCAwIDAgMS0uMDMzMi4wNjE1TDkuNzQgMTkuOTUwMmE0LjQ5OTIgNC40OTkyIDAgMCAxLTYuMTQwOC0xLjY0NjR6TTIuMzQwOCA3Ljg5NTZhNC40ODUgNC40ODUgMCAwIDEgMi4zNjU1LTEuOTcyOFYxMS42YS43NjY0Ljc2NjQgMCAwIDAgLjM4NzkuNjc2NWw1LjgxNDQgMy4zNTQzLTIuMDIwMSAxLjE2ODVhLjA3NTcuMDc1NyAwIDAgMS0uMDcxIDBsLTQuODMwMy0yLjc4NjVBNC41MDQgNC41MDQgMCAwIDEgMi4zNDA4IDcuODcyem0xNi41OTYzIDMuODU1OEwxMy4xMDM4IDguMzY0IDE1LjExOTIgNy4yYS4wNzU3LjA3NTcgMCAwIDEgLjA3MSAwbDQuODMwMyAyLjc5MTNhNC40OTQ0IDQuNDk0NCAwIDAgMS0uNjc2NSA4LjEwNDJ2LTUuNjc3MmEuNzkuNzkgMCAwIDAtLjQwNy0uNjY3em0yLjAxMDctMy4wMjMxbC0uMTQyLS4wODUyLTQuNzczNS0yLjc4MThhLjc3NTkuNzc1OSAwIDAgMC0uNzg1NCAwTDkuNDA5IDkuMjI5N1Y2Ljg5NzRhLjA2NjIuMDY2MiAwIDAgMSAuMDI4NC0uMDYxNWw0LjgzMDMtMi43ODY2YTQuNDk5MiA0LjQ5OTIgMCAwIDEgNi42ODAyIDQuNjZ6TTguMzA2NSAxMi44NjNsLTIuMDItMS4xNjM4YS4wODA0LjA4MDQgMCAwIDEtLjAzOC0uMDU2N1Y2LjA3NDJhNC40OTkyIDQuNDk5MiAwIDAgMSA3LjM3NTctMy40NTM3bC0uMTQyLjA4MDVMOC43MDQgNS40NTlhLjc5NDguNzk0OCAwIDAgMC0uMzkyNy42ODEzem0xLjA5NzYtMi4zNjU0bDIuNjAyLTEuNDk5OCAyLjYwNjkgMS40OTk4djIuOTk5NGwtMi41OTc0IDEuNDk5Ny0yLjYwNjctMS40OTk3WiIvPjwvc3ZnPg%3D%3D" alt="Codex">
  <img src="https://img.shields.io/badge/Windsurf-0B100F?style=for-the-badge&logo=windsurf&logoColor=white" alt="Windsurf">
  <img src="https://img.shields.io/badge/VS%20Code-007ACC?style=for-the-badge&logo=data%3Aimage%2Fsvg%2Bxml%3Bbase64%2CPHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAxMjggMTI4Ij48bWFzayBpZD0iYSIgd2lkdGg9IjEyOCIgaGVpZ2h0PSIxMjgiIHg9IjAiIHk9IjAiIG1hc2tVbml0cz0idXNlclNwYWNlT25Vc2UiIHN0eWxlPSJtYXNrLXR5cGU6YWxwaGEiPjxwYXRoIGZpbGw9IiNmZmYiIGZpbGwtcnVsZT0iZXZlbm9kZCIgZD0iTTkwLjc2NyAxMjcuMTI2YTcuOTY4IDcuOTY4IDAgMCAwIDYuMzUtLjI0NGwyNi4zNTMtMTIuNjgxYTggOCAwIDAgMCA0LjUzLTcuMjA5VjIxLjAwOWE4IDggMCAwIDAtNC41My03LjIxTDk3LjExNyAxLjEyYTcuOTcgNy45NyAwIDAgMC05LjA5MyAxLjU0OGwtNTAuNDUgNDYuMDI2TDE1LjYgMzIuMDEzYTUuMzI4IDUuMzI4IDAgMCAwLTYuODA3LjMwMmwtNy4wNDggNi40MTFhNS4zMzUgNS4zMzUgMCAwIDAtLjAwNiA3Ljg4OEwyMC43OTYgNjQgMS43NCA4MS4zODdhNS4zMzYgNS4zMzYgMCAwIDAgLjAwNiA3Ljg4N2w3LjA0OCA2LjQxMWE1LjMyNyA1LjMyNyAwIDAgMCA2LjgwNy4zMDNsMjEuOTc0LTE2LjY4IDUwLjQ1IDQ2LjAyNWE3Ljk2IDcuOTYgMCAwIDAgMi43NDMgMS43OTNabTUuMjUyLTkyLjE4M0w1Ny43NCA2NGwzOC4yOCAyOS4wNThWMzQuOTQzWiIgY2xpcC1ydWxlPSJldmVub2RkIi8%2BPC9tYXNrPjxnIG1hc2s9InVybCgjYSkiPjxwYXRoIGZpbGw9IiMwMDY1QTkiIGQ9Ik0xMjMuNDcxIDEzLjgyIDk3LjA5NyAxLjEyQTcuOTczIDcuOTczIDAgMCAwIDg4IDIuNjY4TDEuNjYyIDgxLjM4N2E1LjMzMyA1LjMzMyAwIDAgMCAuMDA2IDcuODg3bDcuMDUyIDYuNDExYTUuMzMzIDUuMzMzIDAgMCAwIDYuODExLjMwM2wxMDMuOTcxLTc4Ljg3NWMzLjQ4OC0yLjY0NiA4LjQ5OC0uMTU4IDguNDk4IDQuMjJ2LS4zMDZhOC4wMDEgOC4wMDEgMCAwIDAtNC41MjktNy4yMDhaIi8%2BPGcgZmlsdGVyPSJ1cmwoI2IpIj48cGF0aCBmaWxsPSIjMDA3QUNDIiBkPSJtMTIzLjQ3MSAxMTQuMTgxLTI2LjM3NCAxMi42OThBNy45NzMgNy45NzMgMCAwIDEgODggMTI1LjMzM0wxLjY2MiA0Ni42MTNhNS4zMzMgNS4zMzMgMCAwIDEgLjAwNi03Ljg4N2w3LjA1Mi02LjQxMWE1LjMzMyA1LjMzMyAwIDAgMSA2LjgxMS0uMzAzbDEwMy45NzEgNzguODc0YzMuNDg4IDIuNjQ3IDguNDk4LjE1OSA4LjQ5OC00LjIxOXYuMzA2YTguMDAxIDguMDAxIDAgMCAxLTQuNTI5IDcuMjA4WiIvPjwvZz48ZyBmaWx0ZXI9InVybCgjYykiPjxwYXRoIGZpbGw9IiMxRjlDRjAiIGQ9Ik05Ny4wOTggMTI2Ljg4MkE3Ljk3NyA3Ljk3NyAwIDAgMSA4OCAxMjUuMzMzYzIuOTUyIDIuOTUyIDggLjg2MSA4LTMuMzE0VjUuOThjMC00LjE3NS01LjA0OC02LjI2Ni04LTMuMzEzYTcuOTc3IDcuOTc3IDAgMCAxIDkuMDk4LTEuNTQ5TDEyMy40NjcgMTMuOEE4IDggMCAwIDEgMTI4IDIxLjAxdjg1Ljk4MmE4IDggMCAwIDEtNC41MzMgNy4yMWwtMjYuMzY5IDEyLjY4MVoiLz48L2c%2BPHBhdGggZmlsbD0idXJsKCNkKSIgZmlsbC1ydWxlPSJldmVub2RkIiBkPSJNOTAuNjkgMTI3LjEyNmE3Ljk2OCA3Ljk2OCAwIDAgMCA2LjM0OS0uMjQ0bDI2LjM1My0xMi42ODFhOCA4IDAgMCAwIDQuNTMtNy4yMVYyMS4wMDlhOCA4IDAgMCAwLTQuNTMtNy4yMUw5Ny4wMzkgMS4xMmE3Ljk3IDcuOTcgMCAwIDAtOS4wOTMgMS41NDhsLTUwLjQ1IDQ2LjAyNi0yMS45NzQtMTYuNjhhNS4zMjggNS4zMjggMCAwIDAtNi44MDcuMzAybC03LjA0OCA2LjQxMWE1LjMzNiA1LjMzNiAwIDAgMC0uMDA2IDcuODg4TDIwLjcxOCA2NCAxLjY2MiA4MS4zODZhNS4zMzUgNS4zMzUgMCAwIDAgLjAwNiA3Ljg4OGw3LjA0OCA2LjQxMWE1LjMyOCA1LjMyOCAwIDAgMCA2LjgwNy4zMDNsMjEuOTc1LTE2LjY4MSA1MC40NSA0Ni4wMjZhNy45NTkgNy45NTkgMCAwIDAgMi43NDIgMS43OTNabTUuMjUyLTkyLjE4NEw1Ny42NjIgNjRsMzguMjggMjkuMDU3VjM0Ljk0M1oiIGNsaXAtcnVsZT0iZXZlbm9kZCIgb3BhY2l0eT0iMC4yNSIgc3R5bGU9Im1peC1ibGVuZC1tb2RlOm92ZXJsYXkiLz48L2c%2BPGRlZnM%2BPGZpbHRlciBpZD0iYiIgd2lkdGg9IjE0NC43NDQiIGhlaWdodD0iMTEzLjQwOCIgeD0iLTguNDExMTUiIHk9IjIyLjU5NDQiIGNvbG9yLWludGVycG9sYXRpb24tZmlsdGVycz0ic1JHQiIgZmlsdGVyVW5pdHM9InVzZXJTcGFjZU9uVXNlIj48ZmVGbG9vZCBmbG9vZC1vcGFjaXR5PSIwIiByZXN1bHQ9IkJhY2tncm91bmRJbWFnZUZpeCIvPjxmZUNvbG9yTWF0cml4IGluPSJTb3VyY2VBbHBoYSIgcmVzdWx0PSJoYXJkQWxwaGEiIHZhbHVlcz0iMCAwIDAgMCAwIDAgMCAwIDAgMCAwIDAgMCAwIDAgMCAwIDAgMTI3IDAiLz48ZmVPZmZzZXQvPjxmZUdhdXNzaWFuQmx1ciBzdGREZXZpYXRpb249IjQuMTY2NjciLz48ZmVDb2xvck1hdHJpeCB2YWx1ZXM9IjAgMCAwIDAgMCAwIDAgMCAwIDAgMCAwIDAgMCAwIDAgMCAwIDAuMjUgMCIvPjxmZUJsZW5kIGluMj0iQmFja2dyb3VuZEltYWdlRml4IiBtb2RlPSJvdmVybGF5IiByZXN1bHQ9ImVmZmVjdDFfZHJvcFNoYWRvd18xXzM2Ii8%2BPGZlQmxlbmQgaW49IlNvdXJjZUdyYXBoaWMiIGluMj0iZWZmZWN0MV9kcm9wU2hhZG93XzFfMzYiIHJlc3VsdD0ic2hhcGUiLz48L2ZpbHRlcj48ZmlsdGVyIGlkPSJjIiB3aWR0aD0iNTYuNjY2NyIgaGVpZ2h0PSIxNDQuMDA3IiB4PSI3OS42NjY3IiB5PSItOC4wMDM1IiBjb2xvci1pbnRlcnBvbGF0aW9uLWZpbHRlcnM9InNSR0IiIGZpbHRlclVuaXRzPSJ1c2VyU3BhY2VPblVzZSI%2BPGZlRmxvb2QgZmxvb2Qtb3BhY2l0eT0iMCIgcmVzdWx0PSJCYWNrZ3JvdW5kSW1hZ2VGaXgiLz48ZmVDb2xvck1hdHJpeCBpbj0iU291cmNlQWxwaGEiIHJlc3VsdD0iaGFyZEFscGhhIiB2YWx1ZXM9IjAgMCAwIDAgMCAwIDAgMCAwIDAgMCAwIDAgMCAwIDAgMCAwIDEyNyAwIi8%2BPGZlT2Zmc2V0Lz48ZmVHYXVzc2lhbkJsdXIgc3RkRGV2aWF0aW9uPSI0LjE2NjY3Ii8%2BPGZlQ29sb3JNYXRyaXggdmFsdWVzPSIwIDAgMCAwIDAgMCAwIDAgMCAwIDAgMCAwIDAgMCAwIDAgMCAwLjI1IDAiLz48ZmVCbGVuZCBpbjI9IkJhY2tncm91bmRJbWFnZUZpeCIgbW9kZT0ib3ZlcmxheSIgcmVzdWx0PSJlZmZlY3QxX2Ryb3BTaGFkb3dfMV8zNiIvPjxmZUJsZW5kIGluPSJTb3VyY2VHcmFwaGljIiBpbjI9ImVmZmVjdDFfZHJvcFNoYWRvd18xXzM2IiByZXN1bHQ9InNoYXBlIi8%2BPC9maWx0ZXI%2BPGxpbmVhckdyYWRpZW50IGlkPSJkIiB4MT0iNjMuOTIyMiIgeDI9IjYzLjkyMjIiIHkxPSIwLjMyOTkwMiIgeTI9IjEyNy42NyIgZ3JhZGllbnRVbml0cz0idXNlclNwYWNlT25Vc2UiPjxzdG9wIHN0b3AtY29sb3I9IiNmZmYiLz48c3RvcCBvZmZzZXQ9IjEiIHN0b3AtY29sb3I9IiNmZmYiIHN0b3Atb3BhY2l0eT0iMCIvPjwvbGluZWFyR3JhZGllbnQ%2BPC9kZWZzPjwvc3ZnPgo%3D" alt="VS Code">
  <img src="https://img.shields.io/badge/Antigravity-4285F4?style=for-the-badge&logo=data%3Aimage%2Fsvg%2Bxml%3Bbase64%2CPHN2ZyB3aWR0aD0iMTIwIiBoZWlnaHQ9IjEyMCIgdmlld0JveD0iMCAwIDEzNiAxMzYiIGZpbGw9Im5vbmUiIHhtbG5zPSJodHRwOi8vd3d3LnczLm9yZy8yMDAwL3N2ZyI%2BCiAgCiAgCiAgPGcgdHJhbnNmb3JtPSJ0cmFuc2xhdGUoMTIgMTApIj4KICAgIDxwYXRoIGQ9Ik04OS42OTkyIDkzLjY5NUM5NC4zNjU5IDk3LjE5NSAxMDEuMzY2IDk0Ljg2MTcgOTQuOTQ5MiA4OC40NDVDNzUuNjk5MiA2OS43NzgzIDc5Ljc4MjUgMTguNDQ1IDU1Ljg2NTkgMTguNDQ1QzMxLjk0OTIgMTguNDQ1IDM2LjAzMjUgNjkuNzc4MyAxNi43ODI1IDg4LjQ0NUM5Ljc4MjUxIDk1LjQ0NSAxNy4zNjU4IDk3LjE5NSAyMi4wMzI1IDkzLjY5NUM0MC4xMTU5IDgxLjQ0NSAzOC45NDkyIDU5Ljg2MTcgNTUuODY1OSA1OS44NjE3QzcyLjc4MjUgNTkuODYxNyA3MS42MTU5IDgxLjQ0NSA4OS42OTkyIDkzLjY5NVoiIGZpbGw9IiNmZmZmZmYiLz4KICAgIDxtYXNrIGlkPSJhZ19mYXZfbSIgc3R5bGU9Im1hc2stdHlwZTphbHBoYSIgbWFza1VuaXRzPSJ1c2VyU3BhY2VPblVzZSIgeD0iMTMiIHk9IjE4IiB3aWR0aD0iODUiIGhlaWdodD0iNzgiPgogICAgICA8cGF0aCBkPSJNODkuNjk5MiA5My42OTVDOTQuMzY1OSA5Ny4xOTUgMTAxLjM2NiA5NC44NjE3IDk0Ljk0OTIgODguNDQ1Qzc1LjY5OTIgNjkuNzc4MyA3OS43ODI1IDE4LjQ0NSA1NS44NjU5IDE4LjQ0NUMzMS45NDkyIDE4LjQ0NSAzNi4wMzI1IDY5Ljc3ODMgMTYuNzgyNSA4OC40NDVDOS43ODI1MSA5NS40NDUgMTcuMzY1OCA5Ny4xOTUgMjIuMDMyNSA5My42OTVDNDAuMTE1OSA4MS40NDUgMzguOTQ5MiA1OS44NjE3IDU1Ljg2NTkgNTkuODYxN0M3Mi43ODI1IDU5Ljg2MTcgNzEuNjE1OSA4MS40NDUgODkuNjk5MiA5My42OTVaIiBmaWxsPSIjZmZmZmZmIi8%2BCiAgICA8L21hc2s%2BCiAgICA8ZyBtYXNrPSJ1cmwoI2FnX2Zhdl9tKSI%2BCiAgICAgIDxnIGZpbHRlcj0idXJsKCNhZ19mYXZfZjApIj48ZWxsaXBzZSBjeD0iMjIuNzg3MyIgY3k9IjI2LjgwOTgiIHJ4PSIyMi43ODczIiByeT0iMjYuODA5OCIgdHJhbnNmb3JtPSJtYXRyaXgoLTAuMTEyNzg0IDAuOTkzNjIgLTAuOTkzNjIgLTAuMTEyNzgxIDY2LjI0NzMgLTE1LjUzNDQpIiBmaWxsPSIjZmZmZmZmIi8%2BPC9nPgogICAgICA8ZyBmaWx0ZXI9InVybCgjYWdfZmF2X2YxKSI%2BPGVsbGlwc2UgY3g9Ijk2LjQ5MSIgY3k9IjM1LjEyMzEiIHJ4PSIyOS41MDA3IiByeT0iMzAuMTQ5MiIgdHJhbnNmb3JtPSJyb3RhdGUoNzYuOTI0MyA5Ni40OTEgMzUuMTIzMSkiIGZpbGw9IiNmZmZmZmYiLz48L2c%2BCiAgICAgIDxnIGZpbHRlcj0idXJsKCNhZ19mYXZfZjIpIj48ZWxsaXBzZSBjeD0iOS4wMjk4OCIgY3k9IjQxLjY2NDciIHJ4PSIzMC44MzIiIHJ5PSIzOS45NDE3IiB0cmFuc2Zvcm09InJvdGF0ZSg3NC4xMjU3IDkuMDI5ODggNDEuNjY0NykiIGZpbGw9IiNmZmZmZmYiLz48L2c%2BCiAgICAgIDxnIGZpbHRlcj0idXJsKCNhZ19mYXZfZjMpIj48ZWxsaXBzZSBjeD0iMTEuMjIxMiIgY3k9IjQyLjg5MTUiIHJ4PSIzMC4yMiIgcnk9IjMzLjI2OTUiIHRyYW5zZm9ybT0icm90YXRlKDQ1LjYwNjUgMTEuMjIxMiA0Mi44OTE1KSIgZmlsbD0iI2ZmZmZmZiIvPjwvZz4KICAgICAgPGcgZmlsdGVyPSJ1cmwoI2FnX2Zhdl9mNCkiPjxlbGxpcHNlIGN4PSI3NS43NTQ2IiBjeT0iMTA0LjgyMiIgcng9IjI5LjAxNzciIHJ5PSIyNy45NDMiIHRyYW5zZm9ybT0icm90YXRlKDc2LjkyNDMgNzUuNzU0NiAxMDQuODIyKSIgZmlsbD0iI2ZmZmZmZiIvPjwvZz4KICAgICAgPGcgZmlsdGVyPSJ1cmwoI2FnX2Zhdl9mNSkiPjxlbGxpcHNlIGN4PSIzMy41NjYxIiBjeT0iMzUuNDA0MyIgcng9IjMzLjU2NjEiIHJ5PSIzNS40MDQzIiB0cmFuc2Zvcm09Im1hdHJpeCgtMC40MDk1MzkgMC45MTIyOTMgLTAuOTEyMjk0IC0wLjQwOTUzNyAxMDEuMjUgLTE1LjE2NzQpIiBmaWxsPSIjZmZmZmZmIi8%2BPC9nPgogICAgICA8ZyBmaWx0ZXI9InVybCgjYWdfZmF2X2Y2KSI%2BPHBhdGggZD0iTTIuNTY4MDIgMTQ5LjY5NUMtMTUuODExNiAxNDIuNDggMTUuNTk4NyA4My4xMTYzIDIzLjQwOTMgNjMuMjIwM0MzMS4yMiA0My4zMjQ0IDUyLjQ1MTQgMzMuMDQ0NyA3MC44MzEgNDAuMjZDODkuMjEwNyA0Ny40NzUzIDExMC45OTYgODcuMjE2MiAxMDMuMTg1IDEwNy4xMTJDOTUuMzc0MiAxMjcuMDA4IDIwLjk0NzcgMTU2LjkxIDIuNTY4MDIgMTQ5LjY5NVoiIGZpbGw9IiNmZmZmZmYiLz48L2c%2BCiAgICAgIDxnIGZpbHRlcj0idXJsKCNhZ19mYXZfZjcpIj48cGF0aCBkPSJNMTEzLjkzNCA3NS44MDc5QzEwOS4wMTMgODEuNTUwOSA5Ni4xNzI0IDc4LjYyMjQgODUuMjUzIDY5LjI2NjdDNzQuMzMzNSA1OS45MTEgNjkuNDcwNCA0Ny42NzExIDc0LjM5MSA0MS45MjhDNzkuMzExNiAzNi4xODUgOTIuMTUyNSAzOS4xMTM2IDEwMy4wNzIgNDguNDY5MkMxMTMuOTkxIDU3LjgyNDkgMTE4Ljg1NSA3MC4wNjQ4IDExMy45MzQgNzUuODA3OVoiIGZpbGw9IiNmZmZmZmYiLz48L2c%2BCiAgICAgIDxnIGZpbHRlcj0idXJsKCNhZ19mYXZfZjgpIj48ZWxsaXBzZSBjeD0iOTIuNjExIiBjeT0iMjMuNzk2MiIgcng9IjQ0LjI0MTEiIHJ5PSIyNy41MDE2IiB0cmFuc2Zvcm09InJvdGF0ZSgzNC4wNzYzIDkyLjYxMSAyMy43OTYyKSIgZmlsbD0iI2ZmZmZmZiIvPjwvZz4KICAgICAgPGcgZmlsdGVyPSJ1cmwoI2FnX2Zhdl9mOSkiPjxlbGxpcHNlIGN4PSIyMy40OTQ5IiBjeT0iMjkuNTg4NyIgcng9IjIzLjcwNzEiIHJ5PSIxMy43ODY5IiB0cmFuc2Zvcm09InJvdGF0ZSgxMTIuNTE2IDIzLjQ5NDkgMjkuNTg4NykiIGZpbGw9IiNmZmZmZmYiLz48L2c%2BCiAgICA8L2c%2BCiAgPC9nPgogIDxkZWZzPgogICAgPGZpbHRlciBpZD0iYWdfZmF2X2YwIiB4PSIyLjQ5MzQ4IiB5PSItMjYuNTQyMyIgd2lkdGg9IjY5LjA4OTkiIGhlaWdodD0iNjEuMjUyNSIgZmlsdGVyVW5pdHM9InVzZXJTcGFjZU9uVXNlIiBjb2xvci1pbnRlcnBvbGF0aW9uLWZpbHRlcnM9InNSR0IiPjxmZUdhdXNzaWFuQmx1ciBzdGREZXZpYXRpb249IjMuODkwMzQiLz48L2ZpbHRlcj4KICAgIDxmaWx0ZXIgaWQ9ImFnX2Zhdl9mMSIgeD0iMjguNzUyNCIgeT0iLTMyLjAzMzMiIHdpZHRoPSIxMzUuNDc3IiBoZWlnaHQ9IjEzNC4zMTMiIGZpbHRlclVuaXRzPSJ1c2VyU3BhY2VPblVzZSIgY29sb3ItaW50ZXJwb2xhdGlvbi1maWx0ZXJzPSJzUkdCIj48ZmVHYXVzc2lhbkJsdXIgc3RkRGV2aWF0aW9uPSIxOC44MDc4Ii8%2BPC9maWx0ZXI%2BCiAgICA8ZmlsdGVyIGlkPSJhZ19mYXZfZjIiIHg9Ii02Mi4yODg0IiB5PSItMjEuOTI1MyIgd2lkdGg9IjE0Mi42MzciIGhlaWdodD0iMTI3LjE4IiBmaWx0ZXJVbml0cz0idXNlclNwYWNlT25Vc2UiIGNvbG9yLWludGVycG9sYXRpb24tZmlsdGVycz0ic1JHQiI%2BPGZlR2F1c3NpYW5CbHVyIHN0ZERldmlhdGlvbj0iMTUuOTg4NCIvPjwvZmlsdGVyPgogICAgPGZpbHRlciBpZD0iYWdfZmF2X2YzIiB4PSItNTIuNTY5NyIgeT0iLTIwLjgzNDYiIHdpZHRoPSIxMjcuNTgyIiBoZWlnaHQ9IjEyNy40NTIiIGZpbHRlclVuaXRzPSJ1c2VyU3BhY2VPblVzZSIgY29sb3ItaW50ZXJwb2xhdGlvbi1maWx0ZXJzPSJzUkdCIj48ZmVHYXVzc2lhbkJsdXIgc3RkRGV2aWF0aW9uPSIxNS45ODg0Ii8%2BPC9maWx0ZXI%2BCiAgICA8ZmlsdGVyIGlkPSJhZ19mYXZfZjQiIHg9IjE3LjM2MTkiIHk9IjQ1LjQ2NDYiIHdpZHRoPSIxMTYuNzg2IiBoZWlnaHQ9IjExOC43MTUiIGZpbHRlclVuaXRzPSJ1c2VyU3BhY2VPblVzZSIgY29sb3ItaW50ZXJwb2xhdGlvbi1maWx0ZXJzPSJzUkdCIj48ZmVHYXVzc2lhbkJsdXIgc3RkRGV2aWF0aW9uPSIxNS4xOTM3Ii8%2BPC9maWx0ZXI%2BCiAgICA8ZmlsdGVyIGlkPSJhZ19mYXZfZjUiIHg9Ii03LjQ0NzY1IiB5PSItNjAuNDczNyIgd2lkdGg9IjEyNS4zMDMiIGhlaWdodD0iMTIyLjg1OCIgZmlsdGVyVW5pdHM9InVzZXJTcGFjZU9uVXNlIiBjb2xvci1pbnRlcnBvbGF0aW9uLWZpbHRlcnM9InNSR0IiPjxmZUdhdXNzaWFuQmx1ciBzdGREZXZpYXRpb249IjEzLjc2OTgiLz48L2ZpbHRlcj4KICAgIDxmaWx0ZXIgaWQ9ImFnX2Zhdl9mNiIgeD0iLTI3LjcwODYiIHk9IjEzLjM1OTciIHdpZHRoPSIxNTcuMTE5IiBoZWlnaHQ9IjE2Mi4wMjkiIGZpbHRlclVuaXRzPSJ1c2VyU3BhY2VPblVzZSIgY29sb3ItaW50ZXJwb2xhdGlvbi1maWx0ZXJzPSJzUkdCIj48ZmVHYXVzc2lhbkJsdXIgc3RkRGV2aWF0aW9uPSIxMi4yOTciLz48L2ZpbHRlcj4KICAgIDxmaWx0ZXIgaWQ9ImFnX2Zhdl9mNyIgeD0iNTAuNDYzOCIgeT0iMTYuOTgxIiB3aWR0aD0iODcuMzk3MyIgaGVpZ2h0PSI4My43NzM4IiBmaWx0ZXJVbml0cz0idXNlclNwYWNlT25Vc2UiIGNvbG9yLWludGVycG9sYXRpb24tZmlsdGVycz0ic1JHQiI%2BPGZlR2F1c3NpYW5CbHVyIHN0ZERldmlhdGlvbj0iMTEuMDAzNiIvPjwvZmlsdGVyPgogICAgPGZpbHRlciBpZD0iYWdfZmF2X2Y4IiB4PSIzNC4yNjA0IiB5PSItMjguNDU3IiB3aWR0aD0iMTE2LjcwMSIgaGVpZ2h0PSIxMDQuNTA2IiBmaWx0ZXJVbml0cz0idXNlclNwYWNlT25Vc2UiIGNvbG9yLWludGVycG9sYXRpb24tZmlsdGVycz0ic1JHQiI%2BPGZlR2F1c3NpYW5CbHVyIHN0ZERldmlhdGlvbj0iOS4yOTM4NSIvPjwvZmlsdGVyPgogICAgPGZpbHRlciBpZD0iYWdfZmF2X2Y5IiB4PSItMTUuMTUyMiIgeT0iLTE1Ljk0OTMiIHdpZHRoPSI3Ny4yOTQxIiBoZWlnaHQ9IjkxLjA3NiIgZmlsdGVyVW5pdHM9InVzZXJTcGFjZU9uVXNlIiBjb2xvci1pbnRlcnBvbGF0aW9uLWZpbHRlcnM9InNSR0IiPjxmZUdhdXNzaWFuQmx1ciBzdGREZXZpYXRpb249IjExLjUwMjciLz48L2ZpbHRlcj4KICA8L2RlZnM%2BCjwvc3ZnPgo%3D" alt="Antigravity">
  <img src="https://img.shields.io/badge/Cline-1F1F1F?style=for-the-badge&logo=data%3Aimage%2Fsvg%2Bxml%3Bbase64%2CPHN2ZyB3aWR0aD0iMTEzIiBoZWlnaHQ9IjExMyIgdmlld0JveD0iMCAwIDExMyAxMTMiIGZpbGw9Im5vbmUiIHhtbG5zPSJodHRwOi8vd3d3LnczLm9yZy8yMDAwL3N2ZyI%2BCjxwYXRoIGQ9Ik01Ni40OTk4IDguOTk4MDVMNTYuNDk5OSA1LjI5ODA1SDU2LjQ5OThWOC45OTgwNVpNNjguNDk5OCAyMC43MDhMNzIuMTk5OCAyMC43MDgxVjIwLjcwOEg2OC40OTk4Wk02Ny45OTI5IDI1TDY0LjM2NjIgMjQuMjY3MUw2My40NzA0IDI4LjdINjcuOTkyOVYyNVpNODQuNDk5OCAyNUw4NC40OTk4IDIxLjNIODQuNDk5OFYyNVpNOTUuNyA0OS43OTk4SDkyVjUxLjIwNjZMOTIuOTM0NiA1Mi4yNThMOTUuNyA0OS43OTk4Wk0xMDguMDI3IDYzLjY2N0wxMTAuNzkzIDYxLjIwODhMMTEwLjc5MiA2MS4yMDg4TDEwOC4wMjcgNjMuNjY3Wk0xMDguMDI3IDY0LjczMDVMMTEwLjc5MiA2Ny4xODg3TDExMC43OTMgNjcuMTg4M0wxMDguMDI3IDY0LjczMDVaTTk1LjcgNzguNTk3N0w5Mi45MzQ2IDc2LjEzOTRMOTIgNzcuMTkwOVY3OC41OTc3SDk1LjdaTTk1LjcgOTIuMjAwMkw5OS4zOTk5IDkyLjIwMDJWOTIuMjAwMkg5NS43Wk04NC40OTk4IDEwMy40VjEwNy4xSDg0LjQ5OThMODQuNDk5OCAxMDMuNFpNMTcuMjk5NiA5Mi4yMDAySDEzLjU5OTZWOTIuMjAwMkwxNy4yOTk2IDkyLjIwMDJaTTE3LjI5OTYgNzguNTk4NkgyMC45OTk2Vjc3LjE5MThMMjAuMDY0OSA3Ni4xNDA0TDE3LjI5OTYgNzguNTk4NlpNNC45NzE0NCA2NC43MzA1TDIuMjA2MDIgNjcuMTg4NkwyLjIwNjExIDY3LjE4ODdMNC45NzE0NCA2NC43MzA1Wk00Ljk3MTQ0IDYzLjY2N0w3LjczNjg1IDY2LjEyNTFMNy43MzY4NSA2Ni4xMjUxTDQuOTcxNDQgNjMuNjY3Wk0xNy4yOTk2IDQ5Ljc5NzlMMjAuMDY1IDUyLjI1NkwyMC45OTk2IDUxLjIwNDZWNDkuNzk3OUgxNy4yOTk2Wk00NS4wMDY2IDI1VjI4LjdINDkuNTI5Mkw0OC42MzMzIDI0LjI2N0w0NS4wMDY2IDI1Wk00NC40OTk4IDIwLjcwOEg0MC43OTk4VjIwLjcwODFMNDQuNDk5OCAyMC43MDhaTTU2LjQ5OTggOC45OTgwNUw1Ni40OTk2IDEyLjY5OEM2MS4xODEyIDEyLjY5ODIgNjQuNzk5OCAxNi4zMjQ3IDY0Ljc5OTggMjAuNzA4SDY4LjQ5OThINzIuMTk5OEM3Mi4xOTk4IDEyLjA0NTIgNjUuMDcyOCA1LjI5ODI5IDU2LjQ5OTkgNS4yOTgwNUw1Ni40OTk4IDguOTk4MDVaTTY4LjQ5OTggMjAuNzA4TDY0Ljc5OTggMjAuNzA3OUM2NC43OTk3IDIxLjYxNTQgNjQuNjYxNCAyMi44MDY2IDY0LjM2NjIgMjQuMjY3MUw2Ny45OTI5IDI1TDcxLjYxOTYgMjUuNzMyOUM3MS45NjkgMjQuMDA0IDcyLjE5OTcgMjIuMjg2NCA3Mi4xOTk4IDIwLjcwODFMNjguNDk5OCAyMC43MDhaTTY3Ljk5MjkgMjVWMjguN0g4NC40OTk4VjI1VjIxLjNINjcuOTkyOVYyNVpNODQuNDk5OCAyNUw4NC40OTk3IDI4LjdDODguNjQxOSAyOC43MDAxIDkyIDMyLjA1ODIgOTIgMzYuMjAwMkg5NS43SDk5LjM5OTlDOTkuMzk5OSAyNy45NzEyIDkyLjcyODcgMjEuMzAwMSA4NC40OTk4IDIxLjNMODQuNDk5OCAyNVpNOTUuNyAzNi4yMDAySDkyVjQ5Ljc5OThIOTUuN0g5OS4zOTk5VjM2LjIwMDJIOTUuN1pNOTUuNyA0OS43OTk4TDkyLjkzNDYgNTIuMjU4TDEwNS4yNjIgNjYuMTI1MkwxMDguMDI3IDYzLjY2N0wxMTAuNzkyIDYxLjIwODhMOTguNDY1MyA0Ny4zNDE2TDk1LjcgNDkuNzk5OFpNMTA4LjAyNyA2My42NjdMMTA1LjI2MiA2Ni4xMjUxQzEwNC4yODUgNjUuMDI2IDEwNC4yODUgNjMuMzcxIDEwNS4yNjEgNjIuMjcyN0wxMDguMDI3IDY0LjczMDVMMTEwLjc5MyA2Ny4xODgzQzExMi4zMDggNjUuNDgzNyAxMTIuMzA4IDYyLjkxNDEgMTEwLjc5MyA2MS4yMDg4TDEwOC4wMjcgNjMuNjY3Wk0xMDguMDI3IDY0LjczMDVMMTA1LjI2MiA2Mi4yNzIyTDkyLjkzNDYgNzYuMTM5NEw5NS43IDc4LjU5NzdMOTguNDY1MyA4MS4wNTU5TDExMC43OTIgNjcuMTg4N0wxMDguMDI3IDY0LjczMDVaTTk1LjcgNzguNTk3N0g5MlY5Mi4yMDAySDk1LjdIOTkuMzk5OVY3OC41OTc3SDk1LjdaTTk1LjcgOTIuMjAwMkw5MiA5Mi4yMDAyQzkxLjk5OTkgOTYuMzQyMiA4OC42NDE4IDk5LjcwMDMgODQuNDk5NyA5OS43MDA0TDg0LjQ5OTggMTAzLjRMODQuNDk5OCAxMDcuMUM5Mi43Mjg3IDEwNy4xIDk5LjM5OTkgMTAwLjQyOSA5OS4zOTk5IDkyLjIwMDJMOTUuNyA5Mi4yMDAyWk04NC40OTk4IDEwMy40Vjk5LjcwMDRIMjguNDk5OFYxMDMuNFYxMDcuMUg4NC40OTk4VjEwMy40Wk0yOC40OTk4IDEwMy40Vjk5LjcwMDRDMjQuMzU3NyA5OS43MDA0IDIwLjk5OTYgOTYuMzQyMyAyMC45OTk2IDkyLjIwMDJMMTcuMjk5NiA5Mi4yMDAyTDEzLjU5OTYgOTIuMjAwMkMxMy41OTk2IDEwMC40MjkgMjAuMjcwNyAxMDcuMSAyOC40OTk4IDEwNy4xVjEwMy40Wk0xNy4yOTk2IDkyLjIwMDJIMjAuOTk5NlY3OC41OTg2SDE3LjI5OTZIMTMuNTk5NlY5Mi4yMDAySDE3LjI5OTZaTTE3LjI5OTYgNzguNTk4NkwyMC4wNjQ5IDc2LjE0MDRMNy43MzY3NiA2Mi4yNzIyTDQuOTcxNDQgNjQuNzMwNUwyLjIwNjExIDY3LjE4ODdMMTQuNTM0MiA4MS4wNTY5TDE3LjI5OTYgNzguNTk4NlpNNC45NzE0NCA2NC43MzA1TDcuNzM2ODUgNjIuMjcyM0M4LjcxMzUzIDYzLjM3MTEgOC43MTM1MyA2NS4wMjY0IDcuNzM2ODUgNjYuMTI1MUw0Ljk3MTQ0IDYzLjY2N0wyLjIwNjAyIDYxLjIwODhDMC42OTA0NzYgNjIuOTEzOCAwLjY5MDQ3NiA2NS40ODM2IDIuMjA2MDIgNjcuMTg4Nkw0Ljk3MTQ0IDY0LjczMDVaTTQuOTcxNDQgNjMuNjY3TDcuNzM2ODUgNjYuMTI1MUwyMC4wNjUgNTIuMjU2TDE3LjI5OTYgNDkuNzk3OUwxNC41MzQxIDQ3LjMzOTdMMi4yMDYwMiA2MS4yMDg4TDQuOTcxNDQgNjMuNjY3Wk0xNy4yOTk2IDQ5Ljc5NzlIMjAuOTk5NlYzNi4yMDAySDE3LjI5OTZIMTMuNTk5NlY0OS43OTc5SDE3LjI5OTZaTTE3LjI5OTYgMzYuMjAwMkgyMC45OTk2QzIwLjk5OTYgMzIuMDU4MSAyNC4zNTc2IDI4LjcgMjguNDk5OCAyOC43VjI1VjIxLjNDMjAuMjcwNyAyMS4zIDEzLjU5OTYgMjcuOTcxMiAxMy41OTk2IDM2LjIwMDJIMTcuMjk5NlpNMjguNDk5OCAyNVYyOC43SDQ1LjAwNjZWMjVWMjEuM0gyOC40OTk4VjI1Wk00NS4wMDY2IDI1TDQ4LjYzMzMgMjQuMjY3QzQ4LjMzODEgMjIuODA2NiA0OC4xOTk4IDIxLjYxNTQgNDguMTk5OCAyMC43MDc5TDQ0LjQ5OTggMjAuNzA4TDQwLjc5OTggMjAuNzA4MUM0MC43OTk4IDIyLjI4NjQgNDEuMDMwNSAyNC4wMDM5IDQxLjM3OTkgMjUuNzMzTDQ1LjAwNjYgMjVaTTQ0LjQ5OTggMjAuNzA4SDQ4LjE5OThDNDguMTk5OCAxNi4zMjQ0IDUxLjgxODIgMTIuNjk4IDU2LjQ5OTggMTIuNjk4VjguOTk4MDVWNS4yOTgwNUM0Ny45MjY0IDUuMjk4MDUgNDAuNzk5OCAxMi4wNDUxIDQwLjc5OTggMjAuNzA4SDQ0LjQ5OThaIiBmaWxsPSIjZmZmZmZmIi8%2BCjxyZWN0IHg9IjY2LjEwMDEiIHk9IjQ5LjgwMDgiIHdpZHRoPSI5LjYiIGhlaWdodD0iMjguOCIgcng9IjQuOCIgZmlsbD0iI2ZmZmZmZiIvPgo8cmVjdCB4PSIzNy4zIiB5PSI0OS44MDA4IiB3aWR0aD0iOS42IiBoZWlnaHQ9IjI4LjgiIHJ4PSI0LjgiIGZpbGw9IiNmZmZmZmYiLz4KPC9zdmc%2BCg%3D%3D" alt="Cline">
  <img src="https://img.shields.io/badge/Roo%20Code-6E56CF?style=for-the-badge&logo=data%3Aimage%2Fsvg%2Bxml%3Bbase64%2CPHN2ZyB3aWR0aD0iMTA2IiBoZWlnaHQ9IjY5IiB2aWV3Qm94PSIwIDAgMTA2IDY5IiBmaWxsPSJub25lIiB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciPgo8cGF0aCBkPSJNODguNDcxOSAyLjg3OTQ2TDg2LjUzMDYgOS44OTkwNkM4Ni40Mjc4IDEwLjI3MDcgODYuMDM5OSAxMC40ODU0IDg1LjY3MDQgMTAuMzc1Mkw1My4xMDYgMC42NTkxMTJDNTIuODg5NCAwLjU5NDQ5MiA1Mi42NTQ5IDAuNjQwMzEyIDUyLjQ3ODYgMC43ODE3MjJMMjAuMjI3OSAyNi42NDQ1QzIwLjEzMzggMjYuNzIgMjAuMDIxNCAyNi43Njk0IDE5LjkwMjEgMjYuNzg3OEwwLjcxMzE1OSAyOS43NDVDMC4zNTc4NDkgMjkuNzk5OCAwLjEwNDUzIDMwLjExODcgMC4xMzE2NCAzMC40NzcyTDAuMjE1MDIgMzEuNTc5OEMwLjI0MTY1IDMxLjkzMiAwLjUzMDUyIDMyLjIwNjkgMC44ODM1OSAzMi4yMTZMMjMuMTcyNCAzMi43OTIyTDIzLjQyNjYgMzIuNzk5M0wzOS44OTU4IDI0LjAwMTlDNDAuMTI2NCAyMy44Nzg4IDQwLjQwNjggMjMuODk2OCA0MC42MTk3IDI0LjA0ODZMNTIuMjg3NSAzMi4zNjU5QzUyLjQ3MDUgMzIuNDk2MyA1Mi41NzgzIDMyLjcwNzggNTIuNTc2MiAzMi45MzI1TDUyLjQ3NzggNDMuOTY4NkM1Mi40NzY1IDQ0LjExMTQgNTIuNTE5NyA0NC4yNTExIDUyLjYwMTQgNDQuMzY4M0w2OS4wMTQ0IDY3LjkxODhDNjkuMTQzMSA2OC4xMDM0IDY5LjM1NCA2OC4yMTM1IDY5LjU3OTEgNjguMjEzNUg3NC43NzQ4Qzc1LjI5MzIgNjguMjEzNSA3NS42MjU1IDY3LjY2MjMgNzUuMzgzNiA2Ny4yMDM5TDYzLjY4NTMgNDUuMDQyN0M2My41NzA5IDQ0LjgyNTkgNjMuNTgwNCA0NC41NjQ3IDYzLjcxMDEgNDQuMzU2OEw2OS44MDk0IDM0LjU4NjFDNjkuODc1OCAzNC40Nzk3IDY5Ljk3IDM0LjM5MzUgNzAuMDgxOSAzNC4zMzY3TDkxLjg4NzkgMjMuMjcxMkM5Mi4xMDk1IDIzLjE1ODggOTIuMzc0NCAyMy4xNzQ1IDkyLjU4MTIgMjMuMzEyM0w5OC44MTI1IDI3LjQ2NTdDOTguOTI1NiAyNy41NDExIDk5LjA1ODQgMjcuNTgxMyA5OS4xOTQzIDI3LjU4MTNIMTA0Ljg1NkMxMDUuNDA0IDI3LjU4MTMgMTA1LjczMiAyNi45NzE2IDEwNS40MyAyNi41MTRMODkuNzA5OSAyLjY4MzlDODkuMzg0NCAyLjE5MDUzIDg4LjYyOTQgMi4zMDk3OSA4OC40NzE5IDIuODc5NDZaIiBmaWxsPSIjZmZmZmZmIi8%2BCjwvc3ZnPgo%3D" alt="Roo Code">
  <img src="https://img.shields.io/badge/OpenClaw-B91C1C?style=for-the-badge&logo=data%3Aimage%2Fsvg%2Bxml%3Bbase64%2CPHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHdpZHRoPSI2NCIgaGVpZ2h0PSI2NCIgdmlld0JveD0iMCAwIDE2IDE2IiByb2xlPSJpbWciIGFyaWEtbGFiZWw9IlBpeGVsIGxvYnN0ZXIiPgogIDxyZWN0IHdpZHRoPSIxNiIgaGVpZ2h0PSIxNiIgZmlsbD0ibm9uZSIvPgogIDwhLS0gb3V0bGluZSAtLT4KICA8ZyBmaWxsPSIjM2EwYTBkIj4KICAgIDxyZWN0IHg9IjEiIHk9IjUiIHdpZHRoPSIxIiBoZWlnaHQ9IjMiLz4KICAgIDxyZWN0IHg9IjIiIHk9IjQiIHdpZHRoPSIxIiBoZWlnaHQ9IjEiLz4KICAgIDxyZWN0IHg9IjIiIHk9IjgiIHdpZHRoPSIxIiBoZWlnaHQ9IjEiLz4KICAgIDxyZWN0IHg9IjMiIHk9IjMiIHdpZHRoPSIxIiBoZWlnaHQ9IjEiLz4KICAgIDxyZWN0IHg9IjMiIHk9IjkiIHdpZHRoPSIxIiBoZWlnaHQ9IjEiLz4KICAgIDxyZWN0IHg9IjQiIHk9IjIiIHdpZHRoPSIxIiBoZWlnaHQ9IjEiLz4KICAgIDxyZWN0IHg9IjQiIHk9IjEwIiB3aWR0aD0iMSIgaGVpZ2h0PSIxIi8%2BCiAgICA8cmVjdCB4PSI1IiB5PSIyIiB3aWR0aD0iNiIgaGVpZ2h0PSIxIi8%2BCiAgICA8cmVjdCB4PSIxMSIgeT0iMiIgd2lkdGg9IjEiIGhlaWdodD0iMSIvPgogICAgPHJlY3QgeD0iMTIiIHk9IjMiIHdpZHRoPSIxIiBoZWlnaHQ9IjEiLz4KICAgIDxyZWN0IHg9IjEyIiB5PSI5IiB3aWR0aD0iMSIgaGVpZ2h0PSIxIi8%2BCiAgICA8cmVjdCB4PSIxMyIgeT0iNCIgd2lkdGg9IjEiIGhlaWdodD0iMSIvPgogICAgPHJlY3QgeD0iMTMiIHk9IjgiIHdpZHRoPSIxIiBoZWlnaHQ9IjEiLz4KICAgIDxyZWN0IHg9IjE0IiB5PSI1IiB3aWR0aD0iMSIgaGVpZ2h0PSIzIi8%2BCiAgICA8cmVjdCB4PSI1IiB5PSIxMSIgd2lkdGg9IjYiIGhlaWdodD0iMSIvPgogICAgPHJlY3QgeD0iNCIgeT0iMTIiIHdpZHRoPSIxIiBoZWlnaHQ9IjEiLz4KICAgIDxyZWN0IHg9IjExIiB5PSIxMiIgd2lkdGg9IjEiIGhlaWdodD0iMSIvPgogICAgPHJlY3QgeD0iMyIgeT0iMTMiIHdpZHRoPSIxIiBoZWlnaHQ9IjEiLz4KICAgIDxyZWN0IHg9IjEyIiB5PSIxMyIgd2lkdGg9IjEiIGhlaWdodD0iMSIvPgogICAgPHJlY3QgeD0iNSIgeT0iMTQiIHdpZHRoPSI2IiBoZWlnaHQ9IjEiLz4KICA8L2c%2BCgogIDwhLS0gYm9keSAtLT4KICA8ZyBmaWxsPSIjZmY0ZjQwIj4KICAgIDxyZWN0IHg9IjUiIHk9IjMiIHdpZHRoPSI2IiBoZWlnaHQ9IjEiLz4KICAgIDxyZWN0IHg9IjQiIHk9IjQiIHdpZHRoPSI4IiBoZWlnaHQ9IjEiLz4KICAgIDxyZWN0IHg9IjMiIHk9IjUiIHdpZHRoPSIxMCIgaGVpZ2h0PSIxIi8%2BCiAgICA8cmVjdCB4PSIzIiB5PSI2IiB3aWR0aD0iMTAiIGhlaWdodD0iMSIvPgogICAgPHJlY3QgeD0iMyIgeT0iNyIgd2lkdGg9IjEwIiBoZWlnaHQ9IjEiLz4KICAgIDxyZWN0IHg9IjQiIHk9IjgiIHdpZHRoPSI4IiBoZWlnaHQ9IjEiLz4KICAgIDxyZWN0IHg9IjUiIHk9IjkiIHdpZHRoPSI2IiBoZWlnaHQ9IjEiLz4KICAgIDxyZWN0IHg9IjUiIHk9IjEyIiB3aWR0aD0iNiIgaGVpZ2h0PSIxIi8%2BCiAgICA8cmVjdCB4PSI2IiB5PSIxMyIgd2lkdGg9IjQiIGhlaWdodD0iMSIvPgogIDwvZz4KCiAgPCEtLSBjbGF3cyAtLT4KICA8ZyBmaWxsPSIjZmY3NzVmIj4KICAgIDxyZWN0IHg9IjEiIHk9IjYiIHdpZHRoPSIyIiBoZWlnaHQ9IjEiLz4KICAgIDxyZWN0IHg9IjIiIHk9IjUiIHdpZHRoPSIxIiBoZWlnaHQ9IjEiLz4KICAgIDxyZWN0IHg9IjIiIHk9IjciIHdpZHRoPSIxIiBoZWlnaHQ9IjEiLz4KICAgIDxyZWN0IHg9IjEzIiB5PSI2IiB3aWR0aD0iMiIgaGVpZ2h0PSIxIi8%2BCiAgICA8cmVjdCB4PSIxMyIgeT0iNSIgd2lkdGg9IjEiIGhlaWdodD0iMSIvPgogICAgPHJlY3QgeD0iMTMiIHk9IjciIHdpZHRoPSIxIiBoZWlnaHQ9IjEiLz4KICA8L2c%2BCgogIDwhLS0gZXllcyAtLT4KICA8ZyBmaWxsPSIjMDgxMDE2Ij4KICAgIDxyZWN0IHg9IjYiIHk9IjUiIHdpZHRoPSIxIiBoZWlnaHQ9IjEiLz4KICAgIDxyZWN0IHg9IjkiIHk9IjUiIHdpZHRoPSIxIiBoZWlnaHQ9IjEiLz4KICA8L2c%2BCiAgPGcgZmlsbD0iI2Y1ZmJmZiI%2BCiAgICA8cmVjdCB4PSI2IiB5PSI0IiB3aWR0aD0iMSIgaGVpZ2h0PSIxIi8%2BCiAgICA8cmVjdCB4PSI5IiB5PSI0IiB3aWR0aD0iMSIgaGVpZ2h0PSIxIi8%2BCiAgPC9nPgo8L3N2Zz4KCg%3D%3D" alt="OpenClaw">
  <img src="https://img.shields.io/badge/Command%20Code-111111?style=for-the-badge&logo=data%3Aimage%2Fsvg%2Bxml%3Bbase64%2CPHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAxMzcgMTM3Ij48dGl0bGU%2BQ29tbWFuZCBDb2RlPC90aXRsZT48cGF0aCBkPSJtOTMuNjYwNCAyNi4xNzg0Yy04Ljk4MiAwLTE2LjI4ODcgNy4zMDY3LTE2LjI4ODcgMTYuMjg4OHY2Ljk4MDloLTE4LjYxNTh2LTYuOTgwOWMwLTguOTgyMS03LjMwNjctMTYuMjg4OC0xNi4yODg3LTE2LjI4ODgtOC45ODIxIDAtMTYuMjg4OCA3LjMwNjctMTYuMjg4OCAxNi4yODg4czcuMzA2NyAxNi4yODg3IDE2LjI4ODggMTYuMjg4N2g2Ljk4MDl2MTguNjE1OGgtNi45ODA5Yy04Ljk4MjEgMC0xNi4yODg4IDcuMzA2Ny0xNi4yODg4IDE2LjI4ODggMCA4Ljk4MjUgNy4zMDY3IDE2LjI4ODUgMTYuMjg4OCAxNi4yODg1IDguOTgyIDAgMTYuMjg4Ny03LjMwNiAxNi4yODg3LTE2LjI4ODV2LTYuOTgxaDE4LjYxNTh2Ni45ODFjMCA4Ljk4MjUgNy4zMDY3IDE2LjI4ODUgMTYuMjg4NyAxNi4yODg1IDguOTgyNiAwIDE2LjI4ODYtNy4zMDYgMTYuMjg4Ni0xNi4yODg1IDAtOC45ODIxLTcuMzA2LTE2LjI4ODgtMTYuMjg4Ni0xNi4yODg4aC02Ljk4MDl2LTE4LjYxNThoNi45ODA5YzguOTgyNiAwIDE2LjI4ODYtNy4zMDY2IDE2LjI4ODYtMTYuMjg4N3MtNy4zMDYtMTYuMjg4OC0xNi4yODg2LTE2LjI4ODh6bS02Ljk4MDkgMjMuMjY5N3YtNi45ODA5YzAtMy44NjI4IDMuMTE4Mi02Ljk4MDkgNi45ODA5LTYuOTgwOSAzLjg2MjggMCA2Ljk4MDYgMy4xMTgxIDYuOTgwNiA2Ljk4MDkgMCAzLjg2MjctMy4xMTc4IDYuOTgwOS02Ljk4MDYgNi45ODA5em0tNDQuMjEyMyAwYy0zLjg2MjggMC02Ljk4MDktMy4xMTgyLTYuOTgwOS02Ljk4MDkgMC0zLjg2MjggMy4xMTgxLTYuOTgwOSA2Ljk4MDktNi45ODA5IDMuODYyNyAwIDYuOTgwOSAzLjExODEgNi45ODA5IDYuOTgwOXY2Ljk4MDl6bTE2LjI4ODcgMjcuOTIzNnYtMTguNjE1OGgxOC42MTU4djE4LjYxNTh6bTM0LjkwNDUgMjMuMjY5M2MtMy44NjI3IDAtNi45ODA5LTMuMTE3OC02Ljk4MDktNi45ODA1di02Ljk4MWg2Ljk4MDljMy44NjI4IDAgNi45ODA2IDMuMTE4MiA2Ljk4MDYgNi45ODEgMCAzLjg2MjctMy4xMTc4IDYuOTgwNS02Ljk4MDYgNi45ODA1em0tNTEuMTkzMiAwYy0zLjg2MjggMC02Ljk4MDktMy4xMTc4LTYuOTgwOS02Ljk4MDUgMC0zLjg2MjggMy4xMTgxLTYuOTgxIDYuOTgwOS02Ljk4MWg2Ljk4MDl2Ni45ODFjMCAzLjg2MjctMy4xMTgyIDYuOTgwNS02Ljk4MDkgNi45ODA1eiIgZmlsbD0iI2ZmZmZmZiIvPjwvc3ZnPg%3D%3D" alt="Command Code">
</p>
<p align="center"><sub>and any other MCP client</sub></p>

<p align="center">
  <a href="https://parvez2017.github.io/lunatap/">Website</a> ·
  <a href="#install">Install</a> ·
  <a href="#see-it-work">Demo</a> ·
  <a href="#what-your-agent-can-do">Tools</a> ·
  <a href="#examples">Examples</a> ·
  <a href="docs/ios.md">iOS guide</a> ·
  <a href="#roadmap">Roadmap</a>
</p>

---

## Install

On a Mac with Xcode, run:

```bash
curl -fsSL https://raw.githubusercontent.com/Parvez2017/lunatap/main/install.sh | bash
```

That one command sets everything up, then adds Lunatap to every AI coding tool it finds on your Mac: Claude Code, Cursor, Codex, Windsurf, VS Code, Antigravity, Cline, Roo Code and OpenClaw. Restart your IDE and ask its agent:

> *Open Settings on the simulator and tell me the iOS version.*

<details>
<summary><b>What the installer does, and its options</b></summary>

<br>

The installer:

1. checks for macOS and Xcode 15 or later;
2. installs [uv](https://docs.astral.sh/uv/), which also brings Python 3.12, if you don't have it;
3. puts Lunatap in `~/.lunatap`;
4. on Xcode 15–26, builds WebDriverAgent for simulators;
5. registers the MCP server with your IDEs (it's listed as `artemis` for now);
6. adds a `lunatap` command.

Run it again to update. Options go after `bash -s --`:

```bash
curl -fsSL https://raw.githubusercontent.com/Parvez2017/lunatap/main/install.sh | bash -s -- --ide cursor
```

| Option | Effect |
|---|---|
| `--ide <name>` | Only this tool: `claude`, `cursor`, `codex`, `windsurf`, `vscode`, `antigravity`, `cline`, `roo`, `openclaw` or `all`. Repeatable. |
| `--dir <path>` | Install somewhere other than `~/.lunatap`. |
| `--skip-wda` | Don't build WebDriverAgent now. |
| `--no-mcp` | Install without touching any IDE. |

**Command Code and other MCP clients.** Any tool that runs a local (stdio) MCP server can use Lunatap. Install with `--no-mcp`, then add this server to the tool's MCP settings:

```json
{
  "lunatap": {
    "command": "~/.lunatap/.venv/bin/python",
    "args": ["-m", "mcp_server"],
    "cwd": "~/.lunatap",
    "env": { "PYTHONPATH": "~/.lunatap", "PYTHONUNBUFFERED": "1" }
  }
}
```

Use full paths if the tool doesn't expand `~`. `lunatap mcp --generate-config all` prints ready-made entries for the supported tools.

**From source** (for contributors):

```bash
git clone https://github.com/Parvez2017/lunatap.git && cd lunatap
uv sync --dev
uv run lunatap mcp --install claude
```

</details>

## See it work

<table>
<tr>
<td width="55%" valign="top">

**You ask:**

> *Build the HelloLunatap example, type "Ada" into the name field, tap the button twice, check the counter, then open About. Make it a walkthrough video.*

**Your agent calls:**

```python
mobile_build(path="examples/HelloLunatap")
mobile_walkthrough(action="start",
                   name="Lunatap drives an iOS app")
mobile_act(action="type", target="Your name",
           text="Ada")
mobile_act(action="tap", target="Tap me")
mobile_act(action="tap", target="Tap me")
mobile_assert(text="Tapped 2 times")   # PASS
mobile_act(action="tap", target="About")
mobile_walkthrough(action="stop")
```

**You get** a captioned `walkthrough.mp4`, a screenshot of every step and a `steps.md`. The video on the right is exactly that file, recorded by Lunatap.

</td>
<td width="45%" align="center" valign="top">
<img src="docs/assets/demo.gif" width="300" alt="Lunatap typing, tapping and navigating in the HelloLunatap example app on an iPhone simulator, with a caption for each step">
</td>
</tr>
</table>

## Why Lunatap

<table>
<tr>
<td width="33%" valign="top">

**🔁 Code → build → test**<br>
`mobile_build` builds your Xcode project, returns compiler errors as `file:line`, and relaunches the app. Your agent fixes code and checks the result in one loop.

</td>
<td width="33%" valign="top">

**👀 Sees what's really there**<br>
The accessibility tree plus on-device text recognition. Elements hidden behind floating bars are dropped, and a tap is refused if the screen moved since the agent last looked.

</td>
<td width="33%" valign="top">

**🧾 Evidence with every step**<br>
Each action reports the app's log lines and HTTP calls made during it, so a failing step carries the reason with it.

</td>
</tr>
<tr>
<td valign="top">

**🔂 Record once, replay in CI**<br>
Save a path as a flow and replay it on every build with `lunatap flow run`. The run fails at the first broken step.

</td>
<td valign="top">

**🎬 Walkthrough videos**<br>
Turn any session into a captioned MP4 with idle moments cut out, ready to share with your team.

</td>
<td valign="top">

**🤖 Or let it run alone**<br>
Hand over a goal in plain English, and Lunatap's own agent plans, acts and verifies it with Gemini, OpenAI or a local model.

</td>
</tr>
</table>

It runs on **simulators** (Xcode 15 and later) and **real iPhones and iPads** with a free Apple developer account, and finds **map pins** that aren't in the accessibility tree.

## What your agent can do

| Tool | What it does |
|---|---|
| `mobile_build` | Build the app from source for a simulator, install it, start its logs and launch it |
| `mobile_observe` | Numbered list of everything on screen, plus the page title (`detect="markers"` adds map pins) |
| `mobile_act` | `tap`, `type`, `swipe`, `long_press`, `press_key`, `open_app`, `open_link`, `alert`, `wait`. Each reply includes the new screen. |
| `mobile_do_step` | One plain-language step ("Open General settings"), resolved and verified by Lunatap |
| `mobile_assert` / `mobile_wait_for` | Check that text is, or isn't, on screen |
| `mobile_logs` | The app's log, lined up with each step |
| `mobile_net` | HTTP traffic through mitmproxy, lined up with each step |
| `mobile_flow` | Record a path, save it, replay it |
| `mobile_walkthrough` | Record a captioned video of the session |
| `mobile_run_task` | Hand a whole goal to Lunatap's own agent |
| `mobile_diagnose` | Find out what's wrong with the setup, and fix what it can |

The harness tools need no model key, because your IDE's agent does the thinking. Only `mobile_run_task` calls a model of its own (see [Models](#models)).

## Examples

<details>
<summary><b>Build your app and see the change</b></summary>

<br>

```bash
lunatap build ~/code/MyApp            # finds the .xcworkspace or .xcodeproj and the scheme
lunatap build ~/code/MyApp --watch    # rebuild and relaunch on every save
```

From your IDE:

> *Add a "Reset" button under the counter, build the app and check that it sets the count back to 0.*

```python
mobile_build(path="~/code/MyApp")     # build → install → start logs → launch
# BUILD FAILED … ContentView.swift:17: cannot convert value of type 'String' to expected argument type 'Int'
mobile_build(path="~/code/MyApp")     # after the fix: built in 2s, relaunched
mobile_act(action="tap", target="Reset")
mobile_assert(text="Tapped 0 times")
```

Builds go to `~/Library/Caches/lunatap/DerivedData`, so Xcode's own build folder is untouched. Simulators only for now.

</details>

<details>
<summary><b>Reproduce a bug with logs and network evidence</b></summary>

<br>

> *Capture logs and network for com.example.shop, add an item to the cart and check out. Tell me what the server said when checkout failed.*

```python
mobile_logs(action="start", bundle_id="com.example.shop")
mobile_net(action="start")            # runs mitmproxy; the reply has the one-time proxy setup
mobile_act(action="tap", target="Add to cart")
mobile_act(action="tap", target="Checkout")      # the reply counts this step's log lines and requests
mobile_logs(action="read", since_step=2, grep="error|403")
mobile_net(action="read", since_step=2, failed_only=True)    # the failing call and the server's reason
```

Network capture needs `brew install mitmproxy`.

</details>

<details>
<summary><b>Record a flow and replay it in CI</b></summary>

<br>

```python
mobile_flow(action="record", name="login")
mobile_act(action="tap", target="Sign in")
mobile_act(action="type", target="Email", text="qa@example.com")
mobile_act(action="tap", target="Continue")
mobile_assert(text="Welcome back")
mobile_flow(action="save")
```

```bash
lunatap flow run login --device-serial <UDID>
lunatap flow run flows/               # every flow in a folder; exits 1 on the first failure
```

A replay checks the screen titles it recorded, so a step that lands on the wrong screen fails. Set `LUNATAP_FLOWS_DIR` to keep flows in your app's repository.

</details>

<details>
<summary><b>Tap pins on a map</b></summary>

<br>

```python
mobile_observe(detect="markers")
# adds elements such as "grey pin (100%)", "green icon (90%)", "cluster of 57+ grey pins (76%)"
mobile_act(action="tap", target=41)   # tap one by its index
```

Each marker has a kind (`pin`, `icon`, or `cluster of N+`) and a confidence. Confidence is lower on satellite imagery.

</details>

<details>
<summary><b>Run a whole task unattended</b></summary>

<br>

```bash
# Flash: one model in a fast observe → act loop
lunatap run "Turn on Dark Mode in Settings and confirm it is on" \
  --platform ios --standalone --device-serial <UDID> --profile flash

# Pro: keeps a plan, checks each action before it runs, verifies checkpoints
lunatap run "Create an account, log out and log back in" \
  --platform ios --standalone --device-serial <UDID> --profile pro
```

Every run saves a trace with screenshots and a screen recording. Browse traces with `lunatap ui` or `lunatap trace`.

</details>

<details>
<summary><b>Use it from Python</b></summary>

<br>

```python
import asyncio
from lunatap.sdk import Agent
from lunatap.sdk.builders import AgentConfigBuilder

async def main():
    agent = Agent(config=AgentConfigBuilder().for_ios_device("<SIMULATOR-UDID>").build())
    try:
        await agent.init()
        print(await agent.run_task(goal="Open Settings and report the iOS version", profile="flash"))
    finally:
        await agent.clean()

asyncio.run(main())
```

</details>

## Models

Only the autonomous agent (`mobile_run_task`, `lunatap run`) and the internal summarizers call a model. Put one setup in `~/.lunatap/.env`:

| Provider | `.env` |
|---|---|
| Gemini | `GOOGLE_API_KEY=…` |
| OpenAI | `OPENAI_API_KEY=sk-…` and `LUNATAP_LLM_PRESET=openai` |
| OpenAI-compatible (OpenRouter, LM Studio, vLLM, LiteLLM, …) | `LUNATAP_LLM_PRESET=openai-compatible`, `OPENAI_BASE_URL=…`, `LUNATAP_LLM_MODEL=…` |
| Ollama | `LUNATAP_LLM_PRESET=local-ollama` with a vision model that calls tools, such as `qwen3-vl` |
| Anthropic | `ANTHROPIC_API_KEY=…`, then set the models in `config/artemis.jsonc` |

The model must accept images and support tool calling.

## Real iPhones

```bash
lunatap doctor        # checks pairing, Developer Mode and WebDriverAgent signing
```

To set up a phone:

1. Pair it in Xcode and turn on Developer Mode.
2. Sign WebDriverAgent with your Apple team; a free account works.
3. Trust the developer certificate on the phone.

The [iOS guide](docs/ios.md#webdriveragent-setup-one-time-per-device) walks through each step. Pass the phone's UDID explicitly: Lunatap never picks a real device on its own.

## How it works

```
  Your AI IDE (Claude Code, Cursor, Codex …)        lunatap CLI · Python SDK · web console
               │  MCP                                            │
     harness tools: your agent steers               autonomous agent: Lunatap steers
     build · observe · act · assert                 Flash: observe → act loop
     logs · net · flow · walkthrough                Pro:   plan → safety check → act → verify
               └──────────────────────┬──────────────────────────┘
                           iOS drivers (lunatap/drivers/ios)
              WebDriverAgent: simulators on Xcode 15–26, real devices
              Xcode device tools: simulators on Xcode 27
```

Each observation merges the accessibility tree with Apple Vision text recognition into one numbered list. Before tapping, Lunatap checks the pixels around the target haven't moved since the agent looked. Every run keeps a trace in `traces/`. Contributor notes are in [CLAUDE.md](CLAUDE.md).

## Troubleshooting

Run `lunatap doctor`, or ask your agent to call `mobile_diagnose`. Either one checks Python, the config, model keys, the device and WebDriverAgent signing, and lists the fixes in order. Common cases are in the [iOS guide](docs/ios.md#troubleshooting).

## Roadmap

**Shipped in 0.1**

- Simulators on Xcode 15–27, plus real iPhones and iPads
- Build from source with `--watch`
- Observe, act and assert, with a pixel check before each tap
- Logs and network capture for each step
- Flows replayed from the CLI
- Walkthrough videos and map-pin detection
- An autonomous agent on Gemini, OpenAI, OpenAI-compatible servers or Ollama

**Next**

1. **Simulator controls:** a 9:41 status bar, location, permissions, push notifications, appearance.
2. **App Store screenshots and previews** at Apple's exact sizes, with device frames and captions.
3. **Real-device consent:** a phone stays view-only until its owner allows control.
4. **One-command device setup:** sign and trust WebDriverAgent, and re-sign before free-team certificates expire.
5. **A CI template:** a GitHub Actions workflow that boots a simulator, builds, replays `flows/` and reports JUnit.
6. **Export flows as XCUITest** to keep in your app's repository.
7. **Builds for real devices,** and walkthroughs recorded on them.

**Later:** simulator pools for parallel flows, visual diffs between builds, and a Claude Code plugin.

Ideas and pull requests are welcome. [Open an issue](https://github.com/Parvez2017/lunatap/issues).

## Contributing

```bash
make test        # hermetic unit tests: no device or model key needed
make lint        # ruff + quality ratchet
make typecheck   # pyright
```

See [CONTRIBUTING.md](CONTRIBUTING.md). Report security issues privately as described in [SECURITY.md](SECURITY.md).

## Credits

Built by [Md Parvej Hosen](https://www.linkedin.com/in/parvej2017/), Founding Engineer at Flight Technologies Inc.

Lunatap began as a fork of [Artemis](https://github.com/google/artemis) by Google, and includes code from [Mobile-Use](https://github.com/minitap-ai/mobile-use) by Minitap. Both are under Apache 2.0; see [NOTICE](NOTICE). The first iOS support came from [Artemis #175](https://github.com/google/artemis/pull/175) by banggaoo.

## License

[Apache License 2.0](LICENSE)
