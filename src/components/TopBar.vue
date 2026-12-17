<template>
  <!-- شريط بخلفية فاتحة مختلفة (#FAFBFD) وخط رفيع تحته، عشان يبان منفصل عن الهيدر (في كل الصفحات) -->
  <div class="w-full relative z-50 bg-[#FAFBFD] border-b border-nahg-dark/[0.07]">
    <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
      <div class="flex items-center justify-between h-11">
        <div class="flex items-center gap-4">
          <div class="flex flex-row-reverse items-center gap-3.5">
            <!-- WhatsApp -->
            <a href="https://wa.me/+966580762699" target="_blank" rel="noopener noreferrer"
              class="text-[#25D366] hover:opacity-75 transition-opacity duration-200" title="WhatsApp">
              <svg width="17" height="17" viewBox="0 0 24 24" fill="currentColor">
                <path
                  d="M12.031 6.172c-3.181 0-5.767 2.586-5.768 5.766-.001 1.298.38 2.27 1.019 3.287l-.582 2.128 2.182-.573c.978.58 1.911.928 3.145.929 3.178 0 5.767-2.587 5.768-5.766.001-3.187-2.575-5.77-5.764-5.771zm3.392 8.244c-.144.405-.837.774-1.17.824-.299.045-.677.063-1.092-.069-.252-.08-.575-.187-.988-.365-1.739-.751-2.874-2.502-2.961-2.617-.087-.116-.708-.94-.708-1.793s.448-1.273.607-1.446c.159-.173.346-.217.462-.217l.332.006c.106.005.249-.04.39.298.144.347.491 1.2.534 1.287.043.087.072.188.014.304-.058.116-.087.188-.173.289l-.26.304c-.087.086-.177.18-.076.354.101.174.449.741.964 1.201.662.591 1.221.774 1.394.86s.275.072.376-.043c.101-.116.433-.506.549-.68.116-.173.231-.145.39-.087s1.011.477 1.184.564.289.13.332.202c.043.073.043.419-.101.824zm-3.423-14.416c-6.627 0-12 5.373-12 12 0 2.158.572 4.186 1.572 5.941l-1.67 6.104 6.257-1.642c1.703.931 3.654 1.463 5.733 1.463 6.627 0 12-5.373 12-12s-5.373-12-12-12zm.108 21.739c-1.879 0-3.633-.526-5.132-1.442l-.367-.225-3.712.974.991-3.619-.247-.393c-1.026-1.633-1.571-3.53-1.571-5.502 0-5.698 4.634-10.332 10.334-10.332 5.7 0 10.334 4.634 10.334 10.332 0 5.699-4.634 10.332-10.332 10.332z" />
              </svg>
            </a>
            <!-- LinkedIn -->
            <a href="https://linkedin.com" target="_blank" rel="noopener noreferrer"
              class="text-[#0A66C2] hover:opacity-75 transition-opacity duration-200" title="LinkedIn">
              <svg width="17" height="17" viewBox="0 0 24 24" fill="currentColor">
                <path
                  d="M19 0h-14c-2.761 0-5 2.239-5 5v14c0 2.761 2.239 5 5 5h14c2.762 0 5-2.239 5-5v-14c0-2.761-2.238-5-5-5zm-11 19h-3v-11h3v11zm-1.5-12.268c-.966 0-1.75-.79-1.75-1.764s.784-1.764 1.75-1.764 1.75.79 1.75 1.764-.783 1.764-1.75 1.764zm13.5 12.268h-3v-5.604c0-3.368-4-3.113-4 0v5.604h-3v-11h3v1.765c1.396-2.586 7-2.777 7 2.476v6.759z" />
              </svg>
            </a>
          </div>
          <div class="w-px h-4 bg-nahg-dark/10 hidden md:block"></div>
          <!-- المكان: لينك لجوجل ماب بأيقونة جوجل ماب الأصلية
               (لو عندكم لينك اللوكيشن بالظبط على جوجل ماب حطه في href) -->
          <a href="https://www.google.com/maps/search/?api=1&query=%D8%A3%D8%A8%D9%87%D8%A7%D8%8C%20%D8%A7%D9%84%D8%B3%D8%B9%D9%88%D8%AF%D9%8A%D8%A9"
            target="_blank" rel="noopener noreferrer" title="افتح على جوجل ماب"
            class="hidden md:flex items-center gap-2 text-sm text-nahg-dark/80 hover:text-nahg-dark transition-colors duration-200">
            <svg width="12" height="17" viewBox="0 0 92.3 132.3" aria-hidden="true">
              <path fill="#1a73e8" d="M60.2 2.2C55.8.8 51 0 46.1 0 32 0 19.3 6.4 10.8 16.5l21.8 18.3L60.2 2.2z" />
              <path fill="#ea4335" d="M10.8 16.5C4.1 24.5 0 34.9 0 46.1c0 8.7 1.7 15.7 4.6 22l28-33.3-21.8-18.3z" />
              <path fill="#4285f4"
                d="M46.2 28.5c9.8 0 17.7 7.9 17.7 17.7 0 4.3-1.6 8.3-4.2 11.4 0 0 13.9-16.6 27.5-32.7-5.6-10.8-15.3-19-27-22.7L32.6 34.8c3.3-3.8 8.1-6.3 13.6-6.3" />
              <path fill="#fbbc04"
                d="M46.2 63.8c-9.8 0-17.7-7.9-17.7-17.7 0-4.3 1.5-8.3 4.1-11.3l-28 33.3c4.8 10.6 12.8 19.2 21 29.9l34.1-40.5c-3.3 3.9-8.1 6.3-13.5 6.3" />
              <path fill="#34a853"
                d="M59.1 109.2c15.4-24.1 33.3-35 33.3-63 0-7.7-1.9-14.9-5.2-21.3L25.6 98c2.6 3.4 5.3 7.3 7.9 11.3 9.4 14.5 6.8 23.1 12.8 23.1s3.4-8.7 12.8-23.2" />
            </svg>
            <span class="font-medium">أبها، السعودية</span>
          </a>
        </div>
        <div class="flex items-center gap-8">
          <div class="flex items-center gap-2.5 text-sm text-nahg-dark/80">
            <span class="font-medium ltr:text-left rtl:text-right" dir="ltr">+966 58 076 2699</span>
            <!-- أيقونة مصمتة بلون الهوية الغامق -->
            <svg width="16" height="16" viewBox="0 0 24 24" class="text-nahg-dark" aria-hidden="true">
              <path fill="currentColor" stroke="currentColor" stroke-width="1.2" stroke-linejoin="round"
                d="M22 16.92v3a2 2 0 0 1-2.18 2 19.79 19.79 0 0 1-8.63-3.07 19.5 19.5 0 0 1-6-6 19.79 19.79 0 0 1-3.07-8.67A2 2 0 0 1 4.11 2h3a2 2 0 0 1 2 1.72 12.84 12.84 0 0 0 .7 2.81 2 2 0 0 1-.45 2.11L8.09 9.91a16 16 0 0 0 6 6l1.27-1.27a2 2 0 0 1 2.11-.45 12.84 12.84 0 0 0 2.81.7A2 2 0 0 1 22 16.92z" />
            </svg>
          </div>
          <div class="w-px h-4 bg-nahg-dark/10 hidden sm:block"></div>
          <div class="hidden sm:flex items-center gap-2.5 text-sm text-nahg-dark/80">
            <span class="font-medium">nahjaltanfith@gmail.com</span>
            <!-- أيقونة مصمتة بلون الهوية الغامق (خط الظرف بلون خلفية التوب بار) -->
            <svg width="17" height="17" viewBox="0 0 24 24" class="text-nahg-dark" aria-hidden="true">
              <path fill="currentColor" d="M4 4h16a2 2 0 0 1 2 2v12a2 2 0 0 1-2 2H4a2 2 0 0 1-2-2V6a2 2 0 0 1 2-2z" />
              <path d="M3 6.5l9 6.5 9-6.5" fill="none" stroke="#FAFBFD" stroke-width="1.8" stroke-linecap="round"
                stroke-linejoin="round" />
            </svg>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>
<script setup>
</script>
<style scoped></style>
