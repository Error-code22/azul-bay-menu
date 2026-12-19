// Azul Bay Cafe - menu data
// Edit prices, notes or availability here. Both the online menu (index.html)
// and the printable hardcopy (print.html) read from this one file.
// Set available: false to mark a dish as Sold Out.

const MENU = [
      // Beef
      { category: "Beef", name: "Beef Stew / Wet Fry + Ugali", price: 250, note: "", available: true },
      { category: "Beef", name: "Beef + Rice", price: 280, note: "", available: true },
      { category: "Beef", name: "Beef + Chapati", price: 290, note: "", available: true },

      // Fish
      { category: "Fish", name: "Fish Stew + Ugali (Small)", price: 150, note: "", available: true },
      { category: "Fish", name: "Fish Stew + Ugali (Medium)", price: 250, note: "", available: true },
      { category: "Fish", name: "Fish Stew + Ugali (Large)", price: 350, note: "", available: true },
      { category: "Fish", name: "Fish Wet Fry + Ugali (Small)", price: 150, note: "", available: true },
      { category: "Fish", name: "Fish Wet Fry + Ugali (Medium)", price: 300, note: "", available: true },
      { category: "Fish", name: "Fish Wet Fry + Ugali (Large)", price: 400, note: "", available: true },
      { category: "Fish", name: "Omena + Ugali (Comrade Price)", price: 100, note: "", available: true },
      { category: "Fish", name: "Omena + Ugali (Standard)", price: 150, note: "", available: true },

      // Chicken & Nyama Choma
      { category: "Chicken & Nyama Choma", name: "Chicken + Ugali (1 Piece)", price: 200, note: "", available: true },
      { category: "Chicken & Nyama Choma", name: "Chicken + Ugali (1/4 Chicken)", price: 400, note: "", available: true },
      { category: "Chicken & Nyama Choma", name: "Whole Chicken", price: 2000, note: "Served with 2 ugali", available: true },
      { category: "Chicken & Nyama Choma", name: "Mbuzi + Ugali (250 g)", price: 250, note: "Nyama choma", available: true },
      { category: "Chicken & Nyama Choma", name: "Mbuzi + Ugali (500 g)", price: 500, note: "Nyama choma", available: true },
      { category: "Chicken & Nyama Choma", name: "Mbuzi + Ugali (1 kg)", price: 1000, note: "Nyama choma", available: true },

      // Beans & Ndengu
      { category: "Beans & Ndengu", name: "Beans + 1 Chapati", price: 100, note: "", available: true },
      { category: "Beans & Ndengu", name: "Beans + Rice", price: 110, note: "", available: true },
      { category: "Beans & Ndengu", name: "Plain Beans", price: 60, note: "", available: true },
      { category: "Beans & Ndengu", name: "Ndengu + 1 Chapati", price: 80, note: "", available: true },
      { category: "Beans & Ndengu", name: "Ndengu + Rice", price: 90, note: "", available: true },
      { category: "Beans & Ndengu", name: "Plain Ndengu", price: 40, note: "", available: true },

      // Githeri / Nyoyo
      { category: "Githeri / Nyoyo", name: "Githeri Plain", price: 100, note: "", available: true },
      { category: "Githeri / Nyoyo", name: "Githeri + Chapati", price: 140, note: "", available: true },
      { category: "Githeri / Nyoyo", name: "Githeri + Rice", price: 150, note: "", available: true },

      // Eggs
      { category: "Eggs", name: "Eggs + Ugali (1 Egg)", price: 100, note: "", available: true },
      { category: "Eggs", name: "Eggs + Ugali (2 Eggs)", price: 150, note: "", available: true },
      { category: "Eggs", name: "Eggs + Ugali (3 Eggs)", price: 200, note: "", available: true },
      { category: "Eggs", name: "Kienyeji Eggs + Ugali & Mboga (1 Egg)", price: 150, note: "With ugali & mboga", available: true },
      { category: "Eggs", name: "Kienyeji Eggs + Ugali & Mboga (2 Eggs)", price: 200, note: "With ugali & mboga", available: true },
      { category: "Eggs", name: "Kienyeji Eggs + Ugali & Mboga (3 Eggs)", price: 250, note: "With ugali & mboga", available: true },

      // Greens
      { category: "Greens", name: "Sukuma + Ugali", price: 60, note: "", available: true },
      { category: "Greens", name: "Kienyeji Greens + Ugali", price: 100, note: "", available: true },

      // Extras
      { category: "Extras", name: "Plain Chapati", price: 40, note: "", available: true },
      { category: "Extras", name: "Plain Rice", price: 50, note: "", available: true }
    ];

// Drinks - shown on page 1 of the hardcopy menu (print.html).
// Taken from the owner's handwritten drinks note ("Kofi" = coffee).
const DRINKS = [
  // Coffee
  { category: "Coffee", name: "White Coffee", price: 100, note: "" },
  { category: "Coffee", name: "Black Coffee", price: 50, note: "" },

  // Soda
  { category: "Soda", name: "Soda (300 ml)", price: 40, note: "" },
  { category: "Soda", name: "Soda (200 ml)", price: 25, note: "" },
  { category: "Soda", name: "Soda (500 ml)", price: 70, note: "" }
];
