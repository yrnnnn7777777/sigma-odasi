// Google Apps Script web uygulamasının adresi (…/exec). Boşsa cevaplar kaydedilemez,
// katılımcıya dosya olarak indirme seçeneği gösterilir.
window.SIGMA_ENDPOINT = "https://script.google.com/macros/s/AKfycbxbM704NNHK-gwrdCu4kZbfnD2VGb0C_jEmoRmFgbqvrpORe1sJE3VQLOBkxzbfvmLQfQ/exec";

// Tek sahne: oda + masa + fincan. "Uygun" düzey üç ölçekte de aynı ortak sahnedir (img/ortak.jpg);
// diğer görsellerde yalnızca bir öğenin ölçeği değişir. Toplam 10 görsel, 45 karşılaştırma.
window.SIGMA_ORTAK = "ortak";
window.SIGMA_ITEM = (o, n) => n === 2 ? window.SIGMA_ORTAK : o + "_" + n;
// Görseller: ölçek × düzey. Kendi görsellerinle değiştirmek için img/ klasöründeki
// dosyaları aynı adlarla değiştirmen yeterli.
window.SIGMA_OLCEKLER = [
  { id: "mekan",   ad: "Mekân",   nesne: "oda" },
  { id: "mobilya", ad: "Mobilya", nesne: "masa" },
  { id: "obje",    ad: "Obje",    nesne: "fincan" }
];
window.SIGMA_DUZEYLER = [
  { n: 1, ad: "Çok küçük", carpan: 0.5 },
  { n: 2, ad: "Uygun",     carpan: 1.0 },
  { n: 3, ad: "Büyük",     carpan: 1.5 },
  { n: 4, ad: "Çok büyük", carpan: 2.0 }
];
