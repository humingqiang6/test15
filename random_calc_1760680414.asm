; x86汇编程序 - 使用寄存器计算和
section .data
    result_msg db 'Sum of registers: ', 0
    newline db 10, 0

section .bss
    sum resb 4

section .text
    global _start

_start:
    ; 将一些值加载到寄存器中
    mov eax, 15      ; 第一个数
    mov ebx, 25      ; 第二个数
    mov ecx, 35      ; 第三个数
    mov edx, 45      ; 第四个数

    ; 计算和 (使用eax作为累加器)
    add eax, ebx     ; eax = eax + ebx = 15 + 25 = 40
    add eax, ecx     ; eax = eax + ecx = 40 + 35 = 75
    add eax, edx     ; eax = eax + edx = 75 + 45 = 120

    ; 将结果保存到内存
    mov [sum], eax

    ; 退出程序
    mov eax, 1       ; sys_exit
    xor ebx, ebx     ; exit status 0
    int 0x80