function fetchData(u, cb) {
  var x = new XMLHttpRequest();
  x.open("GET", u);
  x.onload = function() {
    if (x.status == 200) {
      cb(null, JSON.parse(x.responseText));
    } else {
      cb("error");
    }
  }
  x.onerror = function() {
    cb("network error");
  }
  x.send();
}

function processUsers(d) {
  var r = [];
  for (var i = 0; i < d.length; i++) {
    if (d[i].age >= 18 && d[i].active == true) {
      var n = d[i].first + " " + d[i].last;
      var o = {};
      o.name = n;
      o.email = d[i].email;
      o.age = d[i].age;
      o.category = d[i].age < 30 ? "young" : d[i].age < 50 ? "middle" : "senior";
      r.push(o);
    }
  }
  r.sort(function(a, b) { return a.name > b.name ? 1 : -1; });
  return r;
}

fetchData("https://api.example.com/users", function(err, data) {
  if (err) {
    console.log("Error: " + err);
    return;
  }
  var result = processUsers(data);
  console.log(result);
});
